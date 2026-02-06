# FFmpeg Filter Complex Guide

## Overview
This document provides patterns and examples for using FFmpeg's filter_complex to edit videos based on deletion tasks.

## Basic Concepts

### Filter Complex
`filter_complex` allows multiple filter chains to be combined and connected.

**Syntax:**
```
[input]filter1=value1:filter2=value2[output];[output]filter3[final]
```

### Trim and Concat
The core pattern for video editing:
1. **Trim** segments from original video
2. **Concat** segments into new video

## Core Pattern

### Basic Template
```bash
ffmpeg -y -i input.mp4 \
  -filter_complex_script filter.txt \
  -map "[outv]" -map "[outa]" \
  -c:v libx264 -crf 18 -c:a aac \
  output.mp4
```

### filter.txt Structure
```
# Video stream 0: trim segment 1
[0:v]trim=start=0:end=1.36,setpts=PTS-STARTPTS[v0];

# Audio stream 0: trim segment 1
[0:a]atrim=start=0:end=1.36,asetpts=PTS-STARTPTS[a0];

# Video stream 1: trim segment 2
[0:v]trim=start=2.54:end=10.5,setpts=PTS-STARTPTS[v1];

# Audio stream 1: trim segment 2
[0:a]atrim=start=2.54:end=10.5,asetpts=PTS-STARTPTS[a1];

# Concat all segments
[v0][a0][v1][a1]concat=n=2:v=1:a=1[outv][outa]
```

## Generating filter.txt from Deletion Tasks

### Input: Deletion Task List
```
口误（N处）：
- [x] 1. `(1.23-1.45)` 删"错误文本" → 保留"正确文本"
- [ ] 2. `(2.34-2.56)` 删"错误文本" → 保留"正确文本"

语气词（N处）：
- [x] 1. `(1.45-2.34)` 删"嗯" 上下文: 我们【嗯】今天

静音（N处）：
- [x] 1. `(3.45-4.20)` 静音0.75s
- [ ] 2. `(5.67-6.00)` 静音0.33s
```

### Algorithm: Calculate Retention Segments

```python
def calculate_retention_segments(video_duration, deletion_tasks):
    """
    Calculate segments to keep based on deletion tasks.

    Args:
        video_duration: Total video duration in seconds
        deletion_tasks: List of (start, end, is_deleted) tuples

    Returns:
        List of (start, end) tuples for segments to keep
    """
    # Sort tasks by start time
    deletion_tasks.sort(key=lambda x: x[0])

    # Create timeline
    timeline = [(0, video_duration, True)]  # (start, end, is_kept)

    for start, end, is_deleted in deletion_tasks:
        if not is_deleted:
            continue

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
```

### Example Calculation

**Input:**
- Video duration: 10s
- Deletions: `(1.23-1.45)`, `(2.34-2.56)`, `(3.45-4.20)`

**Calculation:**
```
Original: [0.00 - 10.00]

After deleting (1.23-1.45):
Keep: [0.00-1.23], [1.45-10.00]

After deleting (2.34-2.56):
Keep: [0.00-1.23], [1.45-2.34], [2.56-10.00]

After deleting (3.45-4.20):
Keep: [0.00-1.23], [1.45-2.34], [2.56-3.45], [4.20-10.00]
```

**Result:**
```
Segments to keep:
1. (0.00, 1.23)
2. (1.45, 2.34)
3. (2.56, 3.45)
4. (4.20, 10.00)
```

## Generating filter.txt

### Python Implementation
```python
def generate_filter_complex(kept_segments, output_file="filter.txt"):
    """
    Generate FFmpeg filter_complex script.

    Args:
        kept_segments: List of (start, end) tuples
        output_file: Path to output filter file
    """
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
    with open(output_file, "w") as f:
        f.write("\n".join(lines))

    return output_file
```

### Example Output
```
[0:v]trim=start=0.00:end=1.23,setpts=PTS-STARTPTS[v0];
[0:a]atrim=start=0.00:end=1.23,asetpts=PTS-STARTPTS[a0];
[0:v]trim=start=1.45:end=2.34,setpts=PTS-STARTPTS[v1];
[0:a]atrim=start=1.45:end=2.34,asetpts=PTS-STARTPTS[a1];
[0:v]trim=start=2.56:end=3.45,setpts=PTS-STARTPTS[v2];
[0:a]atrim=start=2.56:end=3.45,asetpts=PTS-STARTPTS[a2];
[0:v]trim=start=4.20:end=10.00,setpts=PTS-STARTPTS[v3];
[0:a]atrim=start=4.20:end=10.00,asetpts=PTS-STARTPTS[a3];
[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[outv][outa]
```

## Advanced Patterns

### 1. Variable Frame Rate Handling
For videos with variable frame rate (VFR):
```bash
[0:v]fps=30,trim=start=0:end=1.23,setpts=PTS-STARTPTS[v0];
```

### 2. Audio/Video Sync Issues
If audio and video drift:
```bash
# Force sync by adjusting audio
[0:a]atrim=start=0:end=1.23,asetpts=PTS-STARTPTS,adelay=0|0[a0];
```

### 3. Crossfade Between Segments
For smoother transitions:
```bash
# Add crossfade (0.2s)
[0:v]trim=start=0:end=1.23,setpts=PTS-STARTPTS[v0];
[0:v]trim=start=1.45:end=2.34,setpts=PTS-STARTPTS[v1];

# Crossfade
[v0][v1]xfade=transition=fade:duration=0.2:offset=1.03[vf];

[vf]trim=start=0:end=2.14,setpts=PTS-STARTPTS[outv]
```

### 4. Speed Adjustment
For slow motion or fast forward:
```bash
# Slow down by 2x
[0:v]trim=start=0:end=1.23,setpts=0.5*PTS[v0];

# Speed up by 2x
[0:v]trim=start=0:end=1.23,setpts=0.5*PTS[v0];
```

### 5. Volume Adjustment
For audio volume changes:
```bash
[0:a]atrim=start=0:end=1.23,asetpts=PTS-STARTPTS,volume=1.5[a0];
```

### 6. Color Correction
For brightness/contrast adjustments:
```bash
[0:v]trim=start=0:end=1.23,setpts=PTS-STARTPTS,
     eq=brightness=0.1:contrast=1.1[v0];
```

## Common Issues & Solutions

### Issue 1: "Invalid filter chain"
**Cause:** Missing semicolon or bracket

**Solution:**
- Check all filters end with `;`
- Check all inputs/outputs are properly bracketed `[v0]`
- Check concat line doesn't end with `;`

### Issue 2: "Timestamp discontinuity"
**Cause:** setpts not applied correctly

**Solution:**
- Always use `setpts=PTS-STARTPTS` after trim
- For audio, use `asetpts=PTS-STARTPTS`

### Issue 3: "Audio/video desync"
**Cause:** Different segment lengths

**Solution:**
- Ensure video and audio use same trim parameters
- Check for variable frame rate (use fps filter)

### Issue 4: "Out of memory"
**Cause:** Too many segments or large video

**Solution:**
- Process in smaller chunks
- Use lower resolution for preview
- Increase system memory or use swap

### Issue 5: "Codec not supported"
**Cause:** Output format issues

**Solution:**
- Use libx264 for video, aac for audio
- Specify output format: `-f mp4`
- Check codec compatibility

## Performance Optimization

### For Long Videos
1. **Use filter_complex_script:** Avoid command line length limits
2. **Process in batches:** Split into multiple FFmpeg calls
3. **Use hardware acceleration:**
   ```bash
   -c:v h264_nvenc  # NVIDIA GPU
   -c:v h264_vaapi  # Intel GPU
   -c:v h264_videotoolbox  # macOS
   ```

### For Real-time Processing
1. **Use streaming:** Process as video is recorded
2. **Lower quality:** Use `-crf 28` for faster encoding
3. **Skip audio:** If not needed, remove audio processing

### For Preview
1. **Lower resolution:** `-vf scale=640:-1`
2. **Faster encoding:** `-preset ultrafast`
3. **Shorter segments:** Process first 30s only

## Testing filter.txt

### Manual Test
```bash
# Test with first 5 seconds
ffmpeg -y -i input.mp4 \
  -filter_complex_script filter.txt \
  -map "[outv]" -map "[outa]" \
  -t 5 \
  -c:v libx264 -crf 18 -c:a aac \
  test_output.mp4
```

### Dry Run (Check Syntax)
```bash
# Just check syntax, don't encode
ffmpeg -y -i input.mp4 \
  -filter_complex_script filter.txt \
  -map "[outv]" -map "[outa]" \
  -f null -
```

## Complete Example

### Input Video: 10s
**Deletions:**
- `(1.23-1.45)` -口误
- `(2.34-2.56)` -口误
- `(3.45-4.20)` -静音

### filter.txt
```
[0:v]trim=start=0.00:end=1.23,setpts=PTS-STARTPTS[v0];
[0:a]atrim=start=0.00:end=1.23,asetpts=PTS-STARTPTS[a0];

[0:v]trim=start=1.45:end=2.34,setpts=PTS-STARTPTS[v1];
[0:a]atrim=start=1.45:end=2.34,asetpts=PTS-STARTPTS[a1];

[0:v]trim=start=2.56:end=3.45,setpts=PTS-STARTPTS[v2];
[0:a]atrim=start=2.56:end=3.45,asetpts=PTS-STARTPTS[a2];

[0:v]trim=start=4.20:end=10.00,setpts=PTS-STARTPTS[v3];
[0:a]atrim=start=4.20:end=10.00,asetpts=PTS-STARTPTS[a3];

[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[outv][outa]
```

### FFmpeg Command
```bash
ffmpeg -y -i input.mp4 \
  -filter_complex_script filter.txt \
  -map "[outv]" -map "[outa]" \
  -c:v libx264 -crf 18 -c:a aac \
  output.mp4
```

### Result
- **Input:** 10s video
- **Output:** ~6.55s video (1.23 + 0.89 + 0.89 + 5.80)
- **Quality:** Lossless (CRF 18)

## References

- [FFmpeg Filter Documentation](https://ffmpeg.org/ffmpeg-filters.html)
- [FFmpeg Concat Filter](https://ffmpeg.org/ffmpeg-filters.html#concat)
- [FFmpeg Trim Filter](https://ffmpeg.org/ffmpeg-filters.html#trim)

## Version History

### 2026-01-27
- Initial documentation
- Added basic patterns
- Added algorithm for segment calculation
- Added advanced patterns
- Added common issues
