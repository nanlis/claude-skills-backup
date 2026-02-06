#!/usr/bin/env python3
"""
Transcribe video and detect speech errors.

Usage:
    python transcribe.py --input video.mp4 --output outputs/

Features:
    - 30s segmentation to avoid timestamp drift
    - FunASR for Chinese transcription with timestamps
    - Speech error detection (repetition, replacement, stutter)
    - Filler word detection
    - Silence detection
    - Generate review稿 with deletion tasks
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import List, Dict, Tuple, Any

try:
    from funasr import AutoModel
except ImportError:
    print("Error: funasr not installed. Run: pip install funasr")
    sys.exit(1)

try:
    import whisper
except ImportError:
    print("Error: whisper not installed. Run: pip install openai-whisper")
    sys.exit(1)


# Constants
SEGMENT_DURATION = 30  # seconds
SILENCE_THRESHOLD = 1.0  # seconds
FILLER_WORDS = ['嗯', '啊', '哎', '诶', '呃', '那个', '就是说', '其实']


def get_video_duration(video_path: str) -> float:
    """Get video duration in seconds."""
    import subprocess
    result = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
         '-of', 'default=noprint_wrappers=1:nokey=1', video_path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip())


def split_video(video_path: str, output_dir: str, segment_duration: int = 30) -> List[str]:
    """Split video into segments."""
    import subprocess

    duration = get_video_duration(video_path)
    segments = []

    for start in range(0, int(duration), segment_duration):
        end = min(start + segment_duration, duration)
        output_path = os.path.join(output_dir, f"segment_{start:06d}_{end:06d}.mp4")

        cmd = [
            'ffmpeg', '-y',
            '-i', video_path,
            '-ss', str(start),
            '-to', str(end),
            '-c', 'copy',
            output_path
        ]

        subprocess.run(cmd, capture_output=True, check=True)
        segments.append(output_path)

    return segments


def transcribe_segment(segment_path: str, model: AutoModel) -> Dict[str, Any]:
    """Transcribe a single segment."""
    result = model.generate(input=segment_path)

    if not result or len(result) == 0:
        return {'text': '', 'timestamps': [], 'tokens': []}

    text = result[0].get('text', '')
    timestamps = result[0].get('timestamp', [])

    # Tokenize text
    tokens = list(text.replace(' ', ''))  # Remove spaces for Chinese

    return {
        'text': text,
        'timestamps': timestamps,
        'tokens': tokens
    }


def adjust_timestamps(transcripts: List[Dict[str, Any]], segment_starts: List[float]) -> Dict[str, Any]:
    """Adjust timestamps from segments to global time."""
    global_text = ''
    global_timestamps = []
    global_tokens = []

    for i, (transcript, segment_start) in enumerate(zip(transcripts, segment_starts)):
        text = transcript['text']
        timestamps = transcript['timestamps']
        tokens = transcript['tokens']

        # Adjust timestamps
        adjusted_timestamps = []
        for ts in timestamps:
            if isinstance(ts, (list, tuple)) and len(ts) == 2:
                adjusted_timestamps.append([ts[0] + segment_start, ts[1] + segment_start])
            else:
                adjusted_timestamps.append(ts)

        global_text += text
        global_timestamps.extend(adjusted_timestamps)
        global_tokens.extend(tokens)

    return {
        'text': global_text,
        'timestamps': global_timestamps,
        'tokens': global_tokens
    }


def detect_repetition(tokens: List[str]) -> List[Dict[str, Any]]:
    """Detect repetition errors."""
    errors = []

    for i in range(len(tokens) - 1):
        if tokens[i] == tokens[i + 1]:
            errors.append({
                'type': 'repetition',
                'position': i,
                'text': tokens[i],
                'correct': tokens[i]
            })

    return errors


def detect_replacement(tokens: List[str]) -> List[Dict[str, Any]]:
    """Detect replacement errors (A-B-A pattern)."""
    errors = []

    for i in range(len(tokens) - 2):
        if tokens[i] == tokens[i + 2] and tokens[i] != tokens[i + 1]:
            errors.append({
                'type': 'replacement',
                'position': i,
                'wrong': tokens[i],
                'correct': tokens[i + 1],
                'full': f"{tokens[i]}{tokens[i+1]}{tokens[i+2]}"
            })

    return errors


def detect_stutter(tokens: List[str]) -> List[Dict[str, Any]]:
    """Detect stutter errors (partial repetition)."""
    errors = []

    for i in range(len(tokens) - 1):
        if len(tokens[i]) < len(tokens[i + 1]) and tokens[i + 1].startswith(tokens[i]):
            errors.append({
                'type': 'stutter',
                'position': i,
                'repeated': tokens[i],
                'full_word': tokens[i + 1]
            })

    return errors


def detect_filler(tokens: List[str]) -> List[Dict[str, Any]]:
    """Detect filler words."""
    errors = []

    for i, token in enumerate(tokens):
        if token in FILLER_WORDS:
            errors.append({
                'type': 'filler',
                'position': i,
                'word': token
            })

    return errors


def detect_silence(timestamps: List[List[float]], threshold: float = SILENCE_THRESHOLD) -> List[Dict[str, Any]]:
    """Detect silence segments."""
    silences = []

    for i in range(len(timestamps) - 1):
        if isinstance(timestamps[i], (list, tuple)) and isinstance(timestamps[i + 1], (list, tuple)):
            gap = timestamps[i + 1][0] - timestamps[i][1]
            if gap >= threshold:
                silences.append({
                    'type': 'silence',
                    'start': timestamps[i][1],
                    'end': timestamps[i + 1][0],
                    'duration': gap
                })

    return silences


def get_context(text: str, position: int, window: int = 3) -> str:
    """Get context around a position."""
    chars = list(text)
    start = max(0, position - window)
    end = min(len(chars), position + window + 1)
    return ''.join(chars[start:end])


def calculate_deletion_timestamps(
    errors: List[Dict[str, Any]],
    timestamps: List[List[float]],
    text: str
) -> List[Dict[str, Any]]:
    """Calculate exact timestamps for deletion tasks."""
    deletion_tasks = []

    for error in errors:
        error_type = error['type']
        position = error['position']

        if error_type == 'repetition':
            # Delete the repeated character
            if position < len(timestamps):
                start, end = timestamps[position]
                deletion_tasks.append({
                    'type': 'repetition',
                    'start': start,
                    'end': end,
                    'text': error['text'],
                    'correct': error['correct'],
                    'context': get_context(text, position)
                })

        elif error_type == 'replacement':
            # Delete the first complete version
            if position + 2 < len(timestamps):
                start = timestamps[position][0]
                end = timestamps[position + 2][1]
                deletion_tasks.append({
                    'type': 'replacement',
                    'start': start,
                    'end': end,
                    'wrong': error['wrong'],
                    'correct': error['correct'],
                    'context': get_context(text, position)
                })

        elif error_type == 'stutter':
            # Delete the repeated part
            if position < len(timestamps):
                start, end = timestamps[position]
                deletion_tasks.append({
                    'type': 'stutter',
                    'start': start,
                    'end': end,
                    'repeated': error['repeated'],
                    'full_word': error['full_word'],
                    'context': get_context(text, position)
                })

        elif error_type == 'filler':
            # Delete from prev end to next start
            if position > 0 and position < len(timestamps) - 1:
                prev_end = timestamps[position - 1][1]
                next_start = timestamps[position + 1][0]
                deletion_tasks.append({
                    'type': 'filler',
                    'start': prev_end,
                    'end': next_start,
                    'word': error['word'],
                    'context': get_context(text, position)
                })

    # Add silences
    for silence in errors:
        if silence['type'] == 'silence':
            deletion_tasks.append({
                'type': 'silence',
                'start': silence['start'],
                'end': silence['end'],
                'duration': silence['duration']
            })

    return deletion_tasks


def generate_review稿(deletion_tasks: List[Dict[str, Any]], output_path: str):
    """Generate review稿 with deletion tasks."""
    lines = ["# 审查稿\n"]

    # Group by type
    by_type = {}
    for task in deletion_tasks:
        t = task['type']
        if t not in by_type:
            by_type[t] = []
        by_type[t].append(task)

    # Speech errors
    if 'repetition' in by_type or 'replacement' in by_type or 'stutter' in by_type:
        lines.append("\n## 口误（{}处）".format(
            len(by_type.get('repetition', [])) +
            len(by_type.get('replacement', [])) +
            len(by_type.get('stutter', []))
        ))

        idx = 1
        for task in by_type.get('repetition', []):
            lines.append(f"- [ ] {idx}. `({task['start']:.2f}-{task['end']:.2f})` 删\"{task['text']}\" → 保留\"{task['correct']}\"")
            idx += 1

        for task in by_type.get('replacement', []):
            lines.append(f"- [ ] {idx}. `({task['start']:.2f}-{task['end']:.2f})` 删\"{task['wrong']}\" → 保留\"{task['correct']}\"")
            idx += 1

        for task in by_type.get('stutter', []):
            lines.append(f"- [ ] {idx}. `({task['start']:.2f}-{task['end']:.2f})` 删\"{task['repeated']}\" → 保留\"{task['full_word']}\"")
            idx += 1

    # Filler words
    if 'filler' in by_type:
        lines.append("\n## 语气词（{}处）".format(len(by_type['filler'])))

        for idx, task in enumerate(by_type['filler'], 1):
            lines.append(f"- [ ] {idx}. `({task['start']:.2f}-{task['end']:.2f})` 删\"{task['word']}\" 上下文: {task['context']}")

    # Silence
    if 'silence' in by_type:
        lines.append("\n## 静音（{}处）".format(len(by_type['silence'])))

        for idx, task in enumerate(by_type['silence'], 1):
            lines.append(f"- [ ] {idx}. `({task['start']:.2f}-{task['end']:.2f})` 静音{task['duration']:.2f}s")

    # Write to file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"✅ Review稿 generated: {output_path}")


def main():
    parser = argparse.ArgumentParser(description='Transcribe video and detect speech errors')
    parser.add_argument('--input', '-i', required=True, help='Input video file')
    parser.add_argument('--output', '-o', default='outputs', help='Output directory')
    parser.add_argument('--model', default='paraformer-zh', help='FunASR model name')

    args = parser.parse_args()

    # Validate input
    if not os.path.exists(args.input):
        print(f"❌ Error: Input file not found: {args.input}")
        sys.exit(1)

    # Create output directory
    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Create temp directory for segments
    temp_dir = output_dir / 'temp'
    temp_dir.mkdir(exist_ok=True)

    print(f"📊 Processing: {args.input}")
    print(f"📁 Output: {output_dir}")

    # Initialize FunASR model
    print("Loading FunASR model...")
    model = AutoModel(
        model=args.model,
        vad_model="fsmn-vad",
        punc_model="ct-punc",
        disable_update=True
    )

    # Split video if needed
    duration = get_video_duration(args.input)
    print(f"⏱️ Video duration: {duration:.2f}s")

    if duration > SEGMENT_DURATION:
        print(f"✂️ Splitting into {int(duration / SEGMENT_DURATION) + 1} segments...")
        segments = split_video(args.input, str(temp_dir), SEGMENT_DURATION)
    else:
        segments = [args.input]

    # Transcribe each segment
    print(f"🎤 Transcribing {len(segments)} segment(s)...")
    transcripts = []
    segment_starts = []

    for i, segment in enumerate(segments):
        if duration > SEGMENT_DURATION:
            # Extract start time from filename
            match = re.search(r'segment_(\d+)_(\d+)', segment)
            if match:
                start = int(match.group(1))
                segment_starts.append(start)
            else:
                segment_starts.append(i * SEGMENT_DURATION)
        else:
            segment_starts.append(0)

        print(f"  Segment {i+1}/{len(segments)}: {segment}")
        transcript = transcribe_segment(segment, model)
        transcripts.append(transcript)

    # Adjust timestamps
    print("⏱️ Adjusting timestamps...")
    global_transcript = adjust_timestamps(transcripts, segment_starts)

    # Save transcript
    transcript_path = output_dir / 'transcript.json'
    with open(transcript_path, 'w', encoding='utf-8') as f:
        json.dump(global_transcript, f, ensure_ascii=False, indent=2)
    print(f"✅ Transcript saved: {transcript_path}")

    # Detect errors
    print("🔍 Detecting speech errors...")
    errors = []

    errors.extend(detect_repetition(global_transcript['tokens']))
    errors.extend(detect_replacement(global_transcript['tokens']))
    errors.extend(detect_stutter(global_transcript['tokens']))
    errors.extend(detect_filler(global_transcript['tokens']))
    errors.extend(detect_silence(global_transcript['timestamps']))

    print(f"  Found {len(errors)} potential issues")

    # Calculate deletion timestamps
    print("⏱️ Calculating deletion timestamps...")
    deletion_tasks = calculate_deletion_timestamps(
        errors,
        global_transcript['timestamps'],
        global_transcript['text']
    )

    # Generate review稿
    review_path = output_dir / 'review.md'
    generate_review稿(deletion_tasks, str(review_path))

    # Save deletion tasks
    deletion_path = output_dir / 'deletion_tasks.json'
    with open(deletion_path, 'w', encoding='utf-8') as f:
        json.dump(deletion_tasks, f, ensure_ascii=False, indent=2)
    print(f"✅ Deletion tasks saved: {deletion_path}")

    # Clean up temp directory
    if duration > SEGMENT_DURATION:
        import shutil
        shutil.rmtree(temp_dir)

    print("\n✅ Transcription complete!")
    print(f"   Transcript: {transcript_path}")
    print(f"   Review稿: {review_path}")
    print(f"   Deletion tasks: {deletion_path}")


if __name__ == '__main__':
    main()
