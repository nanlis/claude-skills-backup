#!/usr/bin/env python3
"""
Generate and burn subtitles into videos.

Usage:
    python subtitle_generator.py --input video.mp4 --output output.mp4

Features:
    - Transcribe video
    - Dictionary correction
    - Generate subtitle script (plain text)
    - User reviews and modifies
    - Match timestamps to generate SRT
    - Burn subtitles into video
"""

import argparse
import json
import os
import re
import sys
import subprocess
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


# Default dictionary
DEFAULT_DICTIONARY = [
    "AI",
    "iPhone",
    "ChatGPT",
    "Claude",
    "skills",
    "API",
    "URL",
    "HTML",
    "CSS",
    "JavaScript",
    "Python",
    "FFmpeg",
    "FunASR",
    "Whisper",
]


def get_video_duration(video_path: str) -> float:
    """Get video duration in seconds."""
    result = subprocess.run(
        ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
         '-of', 'default=noprint_wrappers=1:nokey=1', video_path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip())


def transcribe_video(video_path: str, model: AutoModel) -> Dict[str, Any]:
    """Transcribe video and return transcript with timestamps."""
    result = model.generate(input=video_path)

    if not result or len(result) == 0:
        return {'text': '', 'timestamps': [], 'tokens': []}

    text = result[0].get('text', '')
    timestamps = result[0].get('timestamp', [])

    return {
        'text': text,
        'timestamps': timestamps
    }


def load_dictionary(dictionary_path: str = None) -> List[str]:
    """Load dictionary for correction."""
    if dictionary_path and os.path.exists(dictionary_path):
        with open(dictionary_path, 'r', encoding='utf-8') as f:
            words = [line.strip() for line in f if line.strip()]
        return words
    return DEFAULT_DICTIONARY


def correct_text(text: str, dictionary: List[str]) -> str:
    """Correct text using dictionary."""
    corrected = text

    # Normalize case for dictionary words
    for word in dictionary:
        # Create case-insensitive pattern
        pattern = re.compile(re.escape(word), re.IGNORECASE)
        corrected = pattern.sub(word, corrected)

    return corrected


def segment_sentences(text: str) -> List[str]:
    """Segment text into sentences."""
    # Split by Chinese punctuation
    sentences = re.split(r'[。！？!?]', text)

    # Filter empty sentences and strip
    sentences = [s.strip() for s in sentences if s.strip()]

    return sentences


def format_for_subtitle(sentences: List[str], max_chars: int = 15) -> List[str]:
    """Format sentences for subtitle (split long lines)."""
    formatted = []

    for sentence in sentences:
        if len(sentence) <= max_chars:
            formatted.append(sentence)
        else:
            # Split at natural break points
            words = re.split(r'[,，.。;；]', sentence)
            if len(words) > 1:
                for word in words:
                    word = word.strip()
                    if word and len(word) <= max_chars:
                        formatted.append(word)
                    elif word:
                        # Split by character count
                        for i in range(0, len(word), max_chars):
                            formatted.append(word[i:i + max_chars])
            else:
                # Split by character count
                for i in range(0, len(sentence), max_chars):
                    formatted.append(sentence[i:i + max_chars])

    return formatted


def generate_subtitle_script(
    transcript: Dict[str, Any],
    dictionary_path: str = None,
    output_path: str = None
) -> str:
    """Generate subtitle script (plain text for user editing)."""
    text = transcript['text']
    dictionary = load_dictionary(dictionary_path)

    # Correct text
    corrected = correct_text(text, dictionary)

    # Segment sentences
    sentences = segment_sentences(corrected)

    # Format for subtitle
    formatted = format_for_subtitle(sentences)

    # Write to file
    script_path = output_path or 'subtitle_script.txt'
    with open(script_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(formatted))

    print(f"✅ Subtitle script generated: {script_path}")
    print(f"   Lines: {len(formatted)}")

    return script_path


def match_timestamps(
    transcript: Dict[str, Any],
    subtitle_script: List[str]
) -> List[Dict[str, Any]]:
    """Match timestamps to subtitle lines."""
    text = transcript['text']
    timestamps = transcript['timestamps']

    # Create character-to-timestamp mapping
    char_timestamps = {}
    for i, ts in enumerate(timestamps):
        if isinstance(ts, (list, tuple)) and len(ts) == 2:
            char_timestamps[i] = {'start': ts[0], 'end': ts[1]}

    # Match each line
    subtitles = []
    text_idx = 0

    for line in subtitle_script:
        # Find line in text
        line_start = text.find(line, text_idx)
        if line_start == -1:
            # Try without spaces
            line_no_space = line.replace(' ', '')
            line_start = text.find(line_no_space, text_idx)

        if line_start == -1:
            print(f"⚠️ Could not find line in text: {line}")
            continue

        # Get timestamps for this line
        line_chars = len(line)
        start_ts = None
        end_ts = None

        for i in range(line_start, min(line_start + line_chars, len(char_timestamps))):
            if i in char_timestamps:
                if start_ts is None:
                    start_ts = char_timestamps[i]['start']
                end_ts = char_timestamps[i]['end']

        if start_ts and end_ts:
            subtitles.append({
                'start': start_ts,
                'end': end_ts,
                'text': line
            })

        text_idx = line_start + line_chars

    return subtitles


def format_srt_time(seconds: float) -> str:
    """Format seconds to SRT timecode (HH:MM:SS,mmm)."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)

    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def generate_srt(subtitles: List[Dict[str, Any]], output_path: str) -> str:
    """Generate SRT file."""
    lines = []

    for i, sub in enumerate(subtitles, 1):
        start = format_srt_time(sub['start'])
        end = format_srt_time(sub['end'])
        text = sub['text']

        lines.append(str(i))
        lines.append(f"{start} --> {end}")
        lines.append(text)
        lines.append("")  # Empty line between subtitles

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    print(f"✅ SRT file generated: {output_path}")
    return output_path


def burn_subtitles(
    input_video: str,
    srt_file: str,
    output_video: str,
    style: str = 'default'
) -> bool:
    """Burn subtitles into video."""
    # Style parameters
    styles = {
        'default': "Fontsize=32,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
                   "BorderStyle=3,Outline=2,Alignment=2,MarginV=30",
        'yellow': "Fontsize=36,PrimaryColour=&H0000FFFF,OutlineColour=&H00000000,"
                  "BorderStyle=3,Outline=3,Alignment=2,MarginV=30",
        'large': "Fontsize=40,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
                 "BorderStyle=3,Outline=4,Alignment=2,MarginV=30",
        'top': "Fontsize=28,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
               "BorderStyle=3,Outline=2,Alignment=8,MarginV=30",
    }

    style_params = styles.get(style, styles['default'])

    cmd = [
        'ffmpeg', '-y',
        '-i', input_video,
        '-vf', f"subtitles={srt_file}:force_style='{style_params}'",
        '-c:a', 'copy',
        output_video
    ]

    print(f"Executing: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True)

    if result.returncode != 0:
        print(f"❌ FFmpeg error: {result.stderr.decode()}")
        return False

    return True


def main():
    parser = argparse.ArgumentParser(description='Generate and burn subtitles')
    parser.add_argument('--input', '-i', required=True, help='Input video file')
    parser.add_argument('--output', '-o', required=True, help='Output video file')
    parser.add_argument('--dictionary', '-d', help='Dictionary file for correction')
    parser.add_argument('--style', '-s', default='default',
                        choices=['default', 'yellow', 'large', 'top'],
                        help='Subtitle style')
    parser.add_argument('--script', help='Subtitle script file (if already generated)')
    parser.add_argument('--srt', help='SRT file (if already generated)')

    args = parser.parse_args()

    # Validate input
    if not os.path.exists(args.input):
        print(f"❌ Error: Input file not found: {args.input}")
        sys.exit(1)

    print(f"📊 Processing: {args.input}")
    print(f"📁 Output: {args.output}")

    # Initialize FunASR model
    print("Loading FunASR model...")
    model = AutoModel(
        model="paraformer-zh",
        vad_model="fsmn-vad",
        punc_model="ct-punc",
        disable_update=True
    )

    # Step 1: Transcribe
    print("\n🎤 Step 1: Transcribing video...")
    transcript = transcribe_video(args.input, model)

    if not transcript['text']:
        print("❌ Error: Transcription failed")
        sys.exit(1)

    print(f"   Transcribed {len(transcript['text'])} characters")

    # Step 2: Generate subtitle script
    print("\n📝 Step 2: Generating subtitle script...")
    script_path = args.script or generate_subtitle_script(transcript, args.dictionary)

    if args.script:
        print(f"   Using existing script: {args.script}")

    # Step 3: User review (simulated)
    print("\n👀 Step 3: User review required")
    print(f"   Please review and edit: {script_path}")
    print("   After editing, press Enter to continue...")

    # In real usage, user would edit the file
    # For automation, we'll continue immediately
    input()

    # Step 4: Read edited script
    print("\n📖 Step 4: Reading edited script...")
    with open(script_path, 'r', encoding='utf-8') as f:
        edited_lines = [line.strip() for line in f if line.strip()]

    print(f"   {len(edited_lines)} lines")

    # Step 5: Match timestamps
    print("\n⏱️ Step 5: Matching timestamps...")
    subtitles = match_timestamps(transcript, edited_lines)

    if not subtitles:
        print("❌ Error: Could not match timestamps")
        sys.exit(1)

    print(f"   Matched {len(subtitles)} subtitles")

    # Step 6: Generate SRT
    print("\n📄 Step 6: Generating SRT file...")
    srt_path = args.srt or 'subtitles.srt'
    generate_srt(subtitles, srt_path)

    if args.srt:
        print(f"   Using existing SRT: {args.srt}")

    # Step 7: Burn subtitles
    print("\n🎬 Step 7: Burning subtitles into video...")
    success = burn_subtitles(args.input, srt_path, args.output, args.style)

    if success:
        print(f"\n✅ Subtitle generation complete!")
        print(f"   Output: {args.output}")
        print(f"   SRT file: {srt_path}")
    else:
        print(f"\n❌ Subtitle burning failed!")
        sys.exit(1)


if __name__ == '__main__':
    main()
