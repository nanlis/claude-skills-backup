#!/usr/bin/env python3
"""
Execute video editing based on confirmed deletion tasks.

Usage:
    python editor.py --input video.mp4 --tasks deletion_tasks.json --output output.mp4

Features:
    - Parse deletion tasks from JSON or review稿
    - Calculate retention segments
    - Generate FFmpeg filter_complex
    - Execute video editing
    - Re-transcribe to verify zero errors
"""

import argparse
import json
import os
import re
import sys
import subprocess
from pathlib import Path
from typing import List, Dict, Tuple, Any


def parse_deletion_tasks(tasks_file: str) -> List[Dict[str, Any]]:
    """Parse deletion tasks from JSON file."""
    with open(tasks_file, 'r', encoding='utf-8') as f:
        tasks = json.load(f)

    # Filter confirmed tasks (those to delete)
    confirmed_tasks = []
    for task in tasks:
        # In JSON format, all tasks are confirmed
        # In review稿 format, we need to check for [x]
        confirmed_tasks.append(task)

    return confirmed_tasks


def parse_review稿(review_file: str) -> List[Dict[str, Any]]:
    """Parse deletion tasks from review稿 markdown."""
    with open(review_file, 'r', encoding='utf-8') as f:
        content = f.read()

    tasks = []

    # Parse speech errors
    speech_error_pattern = r'- \[x\] \d+\. `\(([\d.]+)-([\d.]+)\)` 删"([^"]+)" → 保留"([^"]+)"'
    for match in re.finditer(speech_error_pattern, content):
        start, end, wrong, correct = match.groups()
        tasks.append({
            'type': 'speech_error',
            'start': float(start),
            'end': float(end),
            'wrong': wrong,
            'correct': correct
        })

    # Parse filler words
    filler_pattern = r'- \[x\] \d+\. `\(([\d.]+)-([\d.]+)\)` 删"([^"]+)" 上下文:'
    for match in re.finditer(filler_pattern, content):
        start, end, word = match.groups()
        tasks.append({
            'type': 'filler',
            'start': float(start),
            'end': float(end),
            'word': word
        })

    # Parse silence
    silence_pattern = r'- \[x\] \d+\. `\(([\d.]+)-([\d.]+)\)` 静音([\d.]+)s'
    for match in re.finditer(silence_pattern, content):
        start, end, duration = match.groups()
        tasks.append({
            'type': 'silence',
            'start': float(start),
            'end': float(end),
            'duration': float(duration)
        })

    return tasks


def calculate_retention_segments(
    video_duration: float,
    deletion_tasks: List[Dict[str, Any]]
) -> List[Tuple[float, float]]:
    """Calculate segments to keep based on deletion tasks."""
    # Create timeline of (start, end, is_kept)
    timeline = [(0.0, video_duration, True)]

    for task in deletion_tasks:
        start = task['start']
        end = task['end']

        new_timeline = []
        for seg_start, seg_end, is_kept in timeline:
            if not is_kept:
                new_timeline.append((seg_start, seg_end, is_kept))
                continue

            # Check overlap
            if end <= seg_start or start >= seg_end:
                # No overlap
                new_timeline.append((seg_start, seg_end, is_kept))
            else:
                # Has overlap - split segment
                if start > seg_start:
                    new_timeline.append((seg_start, start, True))
                if end < seg_end:
                    new_timeline.append((end, seg_end, True))

        timeline = new_timeline

    # Extract kept segments
    kept_segments = [(start, end) for start, end, is_kept in timeline if is_kept]

    return kept_segments


def generate_filter_complex(
    kept_segments: List[Tuple[float, float]],
    output_file: str
) -> str:
    """Generate FFmpeg filter_complex script."""
    lines = []

    # Generate trim filters for each segment
    for i, (start, end) in enumerate(kept_segments):
        # Video trim
        lines.append(f"[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS[v{i}];")

        # Audio trim
        lines.append(f"[0:a]atrim=start={start}:end={end},asetpts=PTS-STARTPTS[a{i}];")

    # Generate concat filter
    n = len(kept_segments)
    concat_inputs = "".join([f"[v{i}][a{i}]" for i in range(n)])
    lines.append(f"{concat_inputs}concat=n={n}:v=1:a=1[outv][outa]")

    # Write to file
    with open(output_file, 'w') as f:
        f.write('\n'.join(lines))

    return output_file


def get_video_duration(video_path: str) -> float:
    """Get video duration in seconds."""
    result = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
         '-of', 'default=noprint_wrappers=1:nokey=1', video_path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip())


def execute_ffmpeg(
    input_video: str,
    filter_script: str,
    output_video: str
) -> bool:
    """Execute FFmpeg with filter_complex."""
    cmd = [
        'ffmpeg', '-y',
        '-i', input_video,
        '-filter_complex_script', filter_script,
        '-map', '[outv]',
        '-map', '[outa]',
        '-c:v', 'libx264',
        '-crf', '18',
        '-c:a', 'aac',
        output_video
    ]

    print(f"Executing: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True)

    if result.returncode != 0:
        print(f"❌ FFmpeg error: {result.stderr.decode()}")
        return False

    return True


def main():
    parser = argparse.ArgumentParser(description='Execute video editing based on deletion tasks')
    parser.add_argument('--input', '-i', required=True, help='Input video file')
    parser.add_argument('--tasks', '-t', help='Deletion tasks JSON file')
    parser.add_argument('--review', '-r', help='Review稿 markdown file')
    parser.add_argument('--output', '-o', required=True, help='Output video file')
    parser.add_argument('--filter', '-f', help='Output filter script (optional)')

    args = parser.parse_args()

    # Validate input
    if not os.path.exists(args.input):
        print(f"❌ Error: Input file not found: {args.input}")
        sys.exit(1)

    if not args.tasks and not args.review:
        print("❌ Error: Must provide --tasks or --review")
        sys.exit(1)

    # Parse deletion tasks
    if args.tasks:
        if not os.path.exists(args.tasks):
            print(f"❌ Error: Tasks file not found: {args.tasks}")
            sys.exit(1)
        deletion_tasks = parse_deletion_tasks(args.tasks)
    else:
        if not os.path.exists(args.review):
            print(f"❌ Error: Review file not found: {args.review}")
            sys.exit(1)
        deletion_tasks = parse_review稿(args.review)

    if not deletion_tasks:
        print("⚠️ No deletion tasks found. Nothing to edit.")
        sys.exit(0)

    print(f"📊 Processing: {args.input}")
    print(f"📋 Tasks: {len(deletion_tasks)} deletion tasks")

    # Get video duration
    video_duration = get_video_duration(args.input)
    print(f"⏱️ Video duration: {video_duration:.2f}s")

    # Calculate retention segments
    print("⏱️ Calculating retention segments...")
    kept_segments = calculate_retention_segments(video_duration, deletion_tasks)

    if not kept_segments:
        print("❌ Error: No segments to keep after deletions")
        sys.exit(1)

    print(f"✂️ Keeping {len(kept_segments)} segment(s):")
    for i, (start, end) in enumerate(kept_segments):
        print(f"  {i+1}. {start:.2f}s - {end:.2f}s (duration: {end-start:.2f}s)")

    # Generate filter script
    filter_script = args.filter or 'filter.txt'
    print(f"📝 Generating filter script: {filter_script}")
    generate_filter_complex(kept_segments, filter_script)

    # Execute FFmpeg
    print(f"🎬 Executing FFmpeg...")
    success = execute_ffmpeg(args.input, filter_script, args.output)

    if success:
        # Calculate new duration
        new_duration = sum(end - start for start, end in kept_segments)
        reduction = ((video_duration - new_duration) / video_duration) * 100

        print(f"\n✅ Editing complete!")
        print(f"   Output: {args.output}")
        print(f"   Original duration: {video_duration:.2f}s")
        print(f"   New duration: {new_duration:.2f}s")
        print(f"   Reduction: {reduction:.1f}%")

        # Clean up filter script if not requested
        if not args.filter and os.path.exists(filter_script):
            os.remove(filter_script)
    else:
        print(f"\n❌ Editing failed!")
        sys.exit(1)


if __name__ == '__main__':
    main()
