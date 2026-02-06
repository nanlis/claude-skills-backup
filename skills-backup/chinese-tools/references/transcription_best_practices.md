# Transcription Best Practices

## Overview
This document provides best practices for transcribing Chinese video content using FunASR, with a focus on oral videos (口播) and speech error detection.

## Why 30s Segmentation

### Problem
FunASR has timestamp drift when processing long videos. The longer the video, the more the timestamps drift from actual time.

### Solution
Split videos into 30-second segments:
- Each segment maintains accurate timestamps
- Prevents cumulative drift
- Makes error detection more precise

### Implementation
```python
# Split video into 30s segments
segment_duration = 30  # seconds
total_duration = get_video_duration(video_path)

for start in range(0, total_duration, segment_duration):
    end = min(start + segment_duration, total_duration)
    # Extract segment
    # Transcribe segment
    # Adjust timestamps to global time
```

## Audio Quality Requirements

### Minimum Requirements
- **Sample rate:** 16kHz or higher
- **Bit depth:** 16-bit or higher
- **Channels:** Mono or stereo
- **Background noise:** < -30dB

### Pre-processing
If audio quality is poor:
1. **Noise reduction:** Use tools like Audacity or FFmpeg filters
2. **Volume normalization:** Ensure consistent volume levels
3. **Sample rate conversion:** Convert to 16kHz if needed

```bash
# FFmpeg: Normalize volume
ffmpeg -i input.mp4 -af "loudnorm=I=-16:LRA=11:TP=-1.5" output.mp4

# FFmpeg: Reduce noise (simple)
ffmpeg -i input.mp4 -af "highpass=f=200,lowpass=f=3000" output.mp4
```

## FunASR Configuration

### Recommended Settings
```python
from funasr import AutoModel

model = AutoModel(
    model="paraformer-zh",           # Main ASR model
    vad_model="fsmn-vad",            # Voice activity detection
    punc_model="ct-punc",            # Punctuation prediction
    disable_update=True,             # Don't auto-update models
    device="cuda" if available else "cpu"
)
```

### Parameter Tuning

| Parameter | Recommended | Notes |
|-----------|-------------|-------|
| batch_size | 1-4 | Higher for GPU, lower for CPU |
| max_new_tokens | 128 | For long sentences |
| chunk_size | 20 | For streaming (not needed for batch) |
| hotword | None | Use for domain-specific terms |

## Timestamp Accuracy

### Expected Accuracy
- **Character-level:** ±0.05s
- **Word-level:** ±0.1s
- **Sentence-level:** ±0.2s

### Verification Method
```python
result = model.generate(input=video_path)

# Check timestamp count vs text length
text = result[0]['text']
timestamps = result[0]['timestamp']

# Each character should have a timestamp
if len(text) == len(timestamps):
    print("✅ Timestamp count matches text length")
else:
    print(f"⚠️ Mismatch: {len(text)} chars vs {len(timestamps)} timestamps")
```

## Handling Common Issues

### 1. Overlapping Speech
**Problem:** Multiple speakers talking simultaneously
**Solution:**
- Use VAD to detect speaker changes
- Segment by speaker if possible
- Note overlapping sections in review稿

### 2. Background Music
**Problem:** Music interferes with speech recognition
**Solution:**
- Use high-pass filter (200Hz) to reduce music
- Manually note sections with heavy music
- Consider manual transcription for critical sections

### 3. Fast Speech
**Problem:** Rapid speech causes recognition errors
**Solution:**
- FunASR handles most fast speech well
- If errors occur, note in review稿 for manual correction
- Consider slowing down audio temporarily (pitch-preserving)

### 4. Accents & Dialects
**Problem:** Non-standard Mandarin
**Solution:**
- FunASR is trained on diverse Mandarin data
- For strong dialects, consider manual transcription
- Use hotword parameter for domain-specific terms

## Post-Transcription Processing

### 1. Text Cleaning
```python
def clean_transcription(text):
    # Remove excessive whitespace
    text = re.sub(r'\s+', ' ', text)

    # Normalize punctuation
    text = text.replace('。', '.').replace('，', ',')

    # Remove special characters (keep Chinese, English, basic punctuation)
    text = re.sub(r'[^\w\s.,!?;:\'"\-]', '', text)

    return text.strip()
```

### 2. Sentence Segmentation
```python
def segment_sentences(text):
    # Split by Chinese punctuation
    sentences = re.split(r'[。！？!?]', text)

    # Filter empty sentences
    sentences = [s.strip() for s in sentences if s.strip()]

    return sentences
```

### 3. Timestamp Alignment
For each sentence, calculate:
- **Start time:** First character's timestamp
- **End time:** Last character's timestamp + 0.1s (buffer)
- **Duration:** End - Start

## Quality Checklist

### Before Transcription
- [ ] Audio quality is acceptable (no heavy noise)
- [ ] Video is split into 30s segments (if >30s)
- [ ] FunASR models are downloaded
- [ ] FFmpeg is installed

### During Transcription
- [ ] Monitor for timestamp drift
- [ ] Check for recognition errors
- [ ] Note any audio quality issues

### After Transcription
- [ ] Verify timestamp count matches text length
- [ ] Check for obvious errors (wrong words)
- [ ] Ensure timestamps are sequential
- [ ] Validate JSON structure

## Performance Optimization

### For Large Videos
1. **Batch processing:** Process multiple segments in parallel
2. **GPU acceleration:** Use CUDA if available
3. **Memory management:** Clear cache between segments

```python
import torch

def process_segment(video_segment):
    result = model.generate(input=video_segment)

    # Clear GPU cache
    if torch.cuda.is_available():
        torch.cuda.empty_cache()

    return result
```

### For Real-time Processing
Consider using FunASR's streaming mode:
```python
model = AutoModel(
    model="paraformer-zh",
    model_revision="v2.0.4",
    disable_update=True
)

# Streaming transcription
result = model.generate(
    input=audio_stream,
    is_final=False  # Streaming mode
)
```

## References

- [FunASR Documentation](https://github.com/alibaba-damo-academy/FunASR)
- [Whisper Documentation](https://github.com/openai/whisper)
- [FFmpeg Documentation](https://ffmpeg.org/documentation.html)

## Version History

### 2026-01-27
- Initial documentation
- Added 30s segmentation rationale
- Added audio quality requirements
- Added FunASR configuration guide
