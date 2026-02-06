---
name: chinese-tools
description: Chinese video editing toolkit for transcription, error correction, subtitle generation, and video editing. Includes tools for oral video processing, speech error detection, FFmpeg-based editing, and subtitle burning. Use when working with Chinese video content, needing transcription, editing, or subtitle generation.
license: MIT
metadata:
  version: 1.0.0
  author: 归藏
  category: video-processing
  domain: chinese-video-editing
  updated: 2026-01-27
  python-tools: transcribe.py, error_detector.py, editor.py, subtitle_generator.py
  frameworks: funasr, whisper, ffmpeg
---

# Chinese Video Tools

A comprehensive toolkit for processing Chinese video content, including transcription, speech error detection, video editing, and subtitle generation.

## Keywords

Chinese video, transcription, 口播, 口误识别, 视频剪辑, 字幕生成, FFmpeg, FunASR, Whisper, video editing, subtitle burning, speech correction

## Quick Start

### For Video Transcription & Error Detection
```bash
python scripts/transcribe.py
```
Transcribes oral videos and identifies speech errors, generating a review稿 with timestamps.

### For Video Editing
```bash
python scripts/editor.py
```
Executes video editing based on confirmed deletion tasks.

### For Subtitle Generation
```bash
python scripts/subtitle_generator.py
```
Generates and burns subtitles into videos.

## Core Workflows

### 1. Transcription & Error Detection (剪口播)

**Input:** Video file (*.mp4)
**Output:** Transcript JSON, review稿, deletion task list

**Process:**
```
1. FunASR 30s segmented transcription (character-level timestamps)
   ↓
2. Identify speech errors (sentence-by-sentence check)
   ↓
3. Identify micro-errors (VAD detection of short segments)
   ↓
4. Identify filler words (嗯/哎/诶, etc.)
   ↓
5. Identify silence (≥1s)
   ↓
6. Generate review稿 (timestamp-driven)
   ↓
7. Output deletion task TodoList
   ↓
[Wait for user confirmation] → User confirms → Execute editing
```

**Why 30s Segmentation:**
FunASR has timestamp drift for long videos. 30s segmentation prevents this.

### 2. Video Editing (剪辑)

**Input:** Confirmed deletion task list
**Output:** Edited video, subtitle files

**Process:**
```
1. Read user-confirmed deletion tasks
   ↓
2. Calculate retention segments
   ↓
3. Generate FFmpeg filter_complex
   ↓
4. Execute editing
   ↓
5. Re-transcribe + review ←───┐
   ↓                          │
   Has errors? ──Yes──────────┘
   ↓ No
6. Generate subtitles (SRT)
   ↓
7. Complete
```

**Loop Until Zero Errors:**
If errors remain after editing, return to transcription step.

### 3. Subtitle Generation (字幕)

**Input:** Video file
**Output:** Subtitled video

**Process:**
```
1. Transcribe video
   ↓
2. Dictionary correction + sentence segmentation
   ↓
3. Output subtitle script (plain text, one sentence per line)
   ↓
[User reviews and modifies]
   ↓
4. User returns modified text
   ↓
5. Match timestamps → Generate SRT
   ↓
6. Burn subtitles into video
```

## Technical Requirements

### Dependencies

| Dependency | Purpose | Installation |
|------------|---------|--------------|
| funasr | Speech error detection | `pip install funasr` |
| modelscope | Model downloading | `pip install modelscope` |
| openai-whisper | Subtitle generation | `pip install openai-whisper` |
| ffmpeg | Video editing | `brew install ffmpeg` (macOS) or `sudo apt install ffmpeg` (Ubuntu) |

### Models

#### FunASR Models (~2GB)
- **paraformer-zh** (953MB) - Speech recognition with timestamps
- **punc_ct** (1.1GB) - Punctuation prediction
- **fsmn-vad** (4MB) - Voice activity detection

#### Whisper Models (~3GB)
- **large-v3** (2.9GB) - High-quality subtitle transcription

**Total:** ~5GB model files (downloaded on first run to `~/.cache/modelscope/` and `~/.cache/whisper/`)

## Output Files

### Transcription & Error Detection
```
01-xxx-v1_transcript.json  # Transcription results (with timestamps)
01-xxx-v1_审查稿.md        # Speech error review稿
01-xxx-v1_删除任务.md      # Deletion task list
```

### Video Editing
```
01-xxx-v2.mp4              # Edited video
01-xxx-v2_transcript.json  # Re-transcription (verification)
01-xxx-v2.srt              # Subtitle file
```

**Versioning:** v1 → v2 → v3...

### Subtitle Generation
```
01-xxx_字幕稿.txt          # Plain text for user editing
01-xxx.srt                 # Subtitle file
01-xxx-字幕.mp4            # Video with burned-in subtitles
```

## Subtitle Specifications

| Rule | Description |
|------|-------------|
| One line per screen | No line breaks, no stacking |
| ≤15 characters per line | Must split if exceeds (4:3 vertical video) |
| No punctuation at end | `你好` not `你好。` |
| Punctuation in middle | `先点这里，再点那里` |

**Default Style:** 24pt white text, black border, bottom center

**Optional Styles:**
- Yellow text (more prominent)
- Larger font (32pt)
- Top position

## Timestamp-Driven Architecture

### Key Principle
**Use timestamps directly, never search text.**

### Deletion Task Format
Each item **must include precise timestamps** `(start-end)`:

```
Speech Errors (N locations):
- [ ] 1. `(start-end)` Delete "错误文本" → Keep "正确文本"

Filler Words (N locations):
- [ ] 1. `(prev_word_end-next_word_start)` Delete "嗯" Context: XX【嗯】YY

Silence (N locations):
- [ ] 1. `(start-end)` Silence Xs
```

### Error Types & Deletion Strategy

| Type | Example | Deletion Strategy |
|------|---------|-------------------|
| Repetition | `拉满新拉满` | Delete only difference ("新") |
| Replacement | `AI就是AI就会` | Delete complete first version ("AI就是") |
| Stutter | `听会会` | Delete first repeated character |

### Critical Rules

1. **Timestamp-driven:** Review稿 directly marks timestamps, editing no longer searches text
2. **Token-by-token analysis:** For "delete front, keep back" errors, check timestamp per token
3. **Check time span:** If error span > 2s, there must be silence, need to split

## Installation Process

### 1. Install Python Dependencies
```bash
pip install funasr modelscope openai-whisper
```

### 2. Install FFmpeg
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Verify
ffmpeg -version
```

### 3. Download FunASR Models (~2GB)
```python
from funasr import AutoModel

model = AutoModel(
    model="paraformer-zh",
    vad_model="fsmn-vad",
    punc_model="ct-punc",
)
print("FunASR models downloaded")
```

### 4. Download Whisper Model (~3GB)
```python
import whisper

model = whisper.load_model("large-v3")
print("Whisper model downloaded")
```

### 5. Verify Environment
```python
from funasr import AutoModel

model = AutoModel(
    model="paraformer-zh",
    vad_model="fsmn-vad",
    punc_model="ct-punc",
    disable_update=True
)

# Test transcription
result = model.generate(input="test.mp4")
print("Text:", result[0]['text'][:50])
print("Timestamp count:", len(result[0]['timestamp']))
print("✅ Environment ready")
```

## Common Issues & Solutions

### Q1: Model Download Slow
**Solution:** Use domestic mirror or manual download

### Q2: ffmpeg Command Not Found
**Solution:** Verify installation and PATH
```bash
which ffmpeg  # Should output path
```

### Q3: funasr Import Error
**Solution:** Check Python version (requires 3.8+)
```bash
python3 --version
```

## Best Practices

### For Transcription
1. Use 30s segmentation to avoid timestamp drift
2. Read `references/transcription_best_practices.md` before executing
3. Ensure clear audio quality

### For Error Detection
1. Read `references/speech_error_methodology.md` before analysis
2. Check for "delete front, keep back" errors carefully
3. Verify time spans > 2s for potential silence

### For Editing
1. Use timestamps directly from review稿
2. Don't re-search text
3. Re-transcribe after editing to verify zero errors

### For Subtitles
1. Keep lines ≤15 characters
2. One line per screen
3. No punctuation at sentence end
4. User must review and modify script before timestamp matching

## Feedback & Learning

### Continuous Improvement
The `self-update` skill allows recording user feedback and updating skill rules:

**Triggers:**
- User corrects AI errors
- User says "remember this", "pay attention in future"
- New general patterns discovered

**Update Process:**
1. Automatically backtrack context to find failure points
2. Read target file to understand existing structure
3. Integrate rules into appropriate sections (not just append!)
4. Record events in feedback log

**Principle:** Rules go into main body, feedback log only records events.

## Success Metrics

✅ **Transcription Quality**
- Timestamp accuracy within 0.1s
- Speech error detection rate > 90%
- Filler word identification complete

✅ **Editing Quality**
- Zero remaining errors after editing
- Smooth transitions (no jarring cuts)
- Audio quality preserved

✅ **Subtitle Quality**
- Timing accuracy
- Readability (≤15 chars/line)
- Visual clarity (appropriate font/position)

## References

- `references/transcription_best_practices.md` - Transcription methodology
- `references/speech_error_methodology.md` - Error detection rules
- `references/ffmpeg_filter_complex_guide.md` - FFmpeg editing patterns
- `references/subtitle_style_guide.md` - Subtitle design standards

## License

MIT License
