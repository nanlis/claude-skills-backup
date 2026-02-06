# Subtitle Style Guide

## Overview
This document provides guidelines for creating readable, aesthetically pleasing subtitles for Chinese video content.

## Basic Requirements

### Character Limits
| Video Format | Max Characters per Line | Max Lines |
|--------------|-------------------------|-----------|
| 16:9 (Landscape) | 15-18 | 2 |
| 9:16 (Vertical) | 10-12 | 1 |
| 4:3 (Square) | 12-15 | 2 |

### Timing Rules
| Rule | Value | Reason |
|------|-------|--------|
| Min duration | 1.0s | Readability |
| Max duration | 7.0s | Attention span |
| Reading speed | 3-5 chars/s | Comfortable pace |
| Line gap | 0.2-0.5s | Breathing room |

## Text Formatting

### Sentence Structure
```
✅ Good:
今天给大家分享一个技巧
很多人可能不知道
其实这个功能藏在设置里面

❌ Bad:
今天给大家分享一个技巧，很多人可能不知道，其实这个功能藏在设置里面
(Too long, hard to read)
```

### Punctuation Rules
| Position | Punctuation | Example |
|----------|-------------|---------|
| **End of sentence** | None | `你好` ✅, `你好。` ❌ |
| **Middle of sentence** | Allowed | `先点这里，再点那里` ✅ |
| **Question** | Use `？` | `这是什么？` ✅ |
| **Exclamation** | Use `！` | `太棒了！` ✅ |

### Line Break Rules
```
✅ Good (break at natural pause):
今天给大家分享一个技巧
很多人可能不知道

❌ Bad (break mid-phrase):
今天给大家分
享一个技巧
```

## Visual Design

### Font Size
| Video Resolution | Recommended Size | Minimum Size |
|------------------|------------------|--------------|
| 1080p (1920x1080) | 32-36px | 28px |
| 720p (1280x720) | 24-28px | 20px |
| 4K (3840x2160) | 48-52px | 40px |
| Vertical (1080x1920) | 28-32px | 24px |

### Position
| Position | Use Case | Example |
|----------|----------|---------|
| **Bottom center** (Default) | Most videos | Standard talking head |
| **Top center** | Bottom occupied | Screen recordings, bottom UI |
| **Center** | Full screen text | Emphasis, quotes |

### Color & Contrast
**Default Style:**
- **Text:** White (#FFFFFF)
- **Outline:** Black (#000000), 2px
- **Background:** None (transparent)

**Alternative Styles:**
| Style | Text Color | Outline | Use Case |
|-------|------------|---------|----------|
| **Standard** | White | Black 2px | Most videos |
| **Emphasis** | Yellow (#FFFF00) | Black 2px | Important points |
| **Dark video** | White | Black 3px | Low contrast backgrounds |
| **Light video** | Black | White 2px | High contrast backgrounds |

### Shadow & Glow
```css
/* Standard */
text-shadow: 2px 2px 0 #000000;

/* Enhanced (for complex backgrounds) */
text-shadow:
  2px 2px 0 #000000,
  -2px -2px 0 #000000,
  2px -2px 0 #000000,
  -2px 2px 0 #000000;
```

## SRT Format

### Structure
```
1
00:00:01,234 --> 00:00:03,456
今天给大家分享一个技巧

2
00:00:03,656 --> 00:00:05,878
很多人可能不知道
```

### Timecode Format
```
HH:MM:SS,mmm
Hours:Minutes:Seconds,Milliseconds

Example:
00:00:01,234  (1.234 seconds)
00:01:30,500  (1 minute 30.5 seconds)
```

### Duration Calculation
```python
def calculate_duration(start, end):
    """
    Calculate subtitle duration in seconds.

    Args:
        start: Start time in seconds (float)
        end: End time in seconds (float)

    Returns:
        Duration in seconds
    """
    return end - start

# Example
start = 1.234
end = 3.456
duration = calculate_duration(start, end)  # 2.222s
```

## Style Variations

### 1. Standard (Default)
```
Font: Arial / Helvetica / 黑体
Size: 32px
Color: White (#FFFFFF)
Outline: Black (#000000), 2px
Position: Bottom center (85% from top)
Line spacing: 1.2
```

### 2. Emphasis (Yellow)
```
Font: Arial Bold / 黑体
Size: 36px
Color: Yellow (#FFFF00)
Outline: Black (#000000), 3px
Position: Bottom center
Use for: Key points, important information
```

### 3. Large (For Accessibility)
```
Font: Arial Bold / 黑体
Size: 40px
Color: White (#FFFFFF)
Outline: Black (#000000), 4px
Position: Bottom center
Use for: Elderly viewers, small screens
```

### 4. Top Position
```
Font: Arial / 黑体
Size: 28px
Color: White (#FFFFFF)
Outline: Black (#000000), 2px
Position: Top center (10% from top)
Use for: Bottom UI obstruction
```

## Common Patterns

### 1. Instructional Videos
```
Pattern: Short, clear steps
Example:
1. 点击设置
2. 选择选项
3. 确认保存
```

### 2. Talking Head Videos
```
Pattern: Conversational, natural breaks
Example:
今天给大家分享一个技巧
很多人可能不知道
其实这个功能藏在设置里面
```

### 3. Educational Content
```
Pattern: Structured, with emphasis
Example:
【概念】人工智能
【定义】让机器模拟人类智能
【应用】语音识别、图像识别
```

### 4. Product Demos
```
Pattern: Action-oriented
Example:
点击这里
拖拽到此处
释放鼠标
```

## Timing Guidelines

### Reading Speed
```
Comfortable: 3-5 characters/second
Fast: 6-8 characters/second (for emphasis)
Slow: 2-3 characters/second (for complex content)
```

### Pause Handling
```
Short pause (0.5-1s): Keep subtitle on screen
Medium pause (1-2s): Consider fading out
Long pause (>2s): Remove subtitle
```

### Overlap Prevention
```
Subtitle 1: 00:00:01,000 --> 00:00:03,000
Subtitle 2: 00:00:03,200 --> 00:00:05,000
              ↑ 0.2s gap
```

## Special Cases

### 1. Long Sentences
```
Original: 今天我想和大家分享一个关于如何提高工作效率的实用技巧
Split:
今天我想和大家分享一个
关于如何提高工作效率的
实用技巧
```

### 2. Numbers & Symbols
```
✅ Good: 1000元, 50%, iPhone 15
❌ Bad: 一千元, 百分之五十, 苹果手机十五
```

### 3. English Words
```
✅ Good: AI, iPhone, ChatGPT
❌ Bad: 人工智能, 苹果手机, 聊天GPT
```

### 4. Emphasis
```
Use brackets for emphasis:
【重要】请仔细阅读
【注意】此操作不可逆
【提示】建议先备份
```

## Quality Checklist

### Before Export
- [ ] All lines ≤15 characters (or 10 for vertical)
- [ ] No punctuation at sentence end
- [ ] Natural line breaks
- [ ] Timing is accurate
- [ ] No overlapping subtitles
- [ ] Duration is readable (1-7s)
- [ ] Font size is appropriate
- [ ] Color contrast is good
- [ ] Position doesn't obstruct content

### After Export
- [ ] Play video with subtitles
- [ ] Check readability on different devices
- [ ] Verify timing sync
- [ ] Test on mobile (vertical format)

## FFmpeg Burn-in Command

### Basic Burn-in
```bash
ffmpeg -i video.mp4 -vf "subtitles=sub.srt:force_style='Fontsize=32,Outline=2'" \
  -c:a copy output.mp4
```

### With Custom Style
```bash
ffmpeg -i video.mp4 \
  -vf "subtitles=sub.srt:force_style='Fontsize=32,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,Outline=2,Alignment=2'" \
  -c:a copy output.mp4
```

### Style Parameters
| Parameter | Value | Description |
|-----------|-------|-------------|
| Fontsize | 24-40 | Font size in points |
| PrimaryColour | &H00RRGGBB | Text color (white: &H00FFFFFF) |
| OutlineColour | &H00RRGGBB | Outline color (black: &H00000000) |
| BorderStyle | 1-4 | 1=outline, 3=box, 4=transparent box |
| Outline | 1-4 | Outline width |
| Alignment | 1-9 | Position (2=bottom center, 8=top center) |
| MarginV | 20-50 | Vertical margin from edge |

## Tools & Software

### Free Tools
| Tool | Platform | Use |
|------|----------|-----|
| **Aegisub** | Windows/Mac/Linux | Subtitle editing |
| **Subtitle Edit** | Windows | Subtitle editing |
| **FFmpeg** | All | Burn-in subtitles |
| **HandBrake** | All | Burn-in subtitles |

### Paid Tools
| Tool | Platform | Use |
|------|----------|-----|
| **Arctime** | Windows/Mac | Subtitle editing & burn-in |
| **剪映** | Windows/Mac/Mobile | All-in-one video editing |

## Common Mistakes

### ❌ Mistake 1: Too Much Text
```
Bad: 今天我想和大家分享一个关于如何在日常工作中提高效率的实用技巧，这个技巧我已经使用了很长时间，效果非常好
Good: 今天分享一个提高效率的技巧
      我已经用了很久，效果很好
```

### ❌ Mistake 2: Wrong Timing
```
Bad: 00:00:01,000 --> 00:00:02,000 (1s for 20 characters)
Good: 00:00:01,000 --> 00:00:05,000 (4s for 20 characters)
```

### ❌ Mistake 3: Poor Contrast
```
Bad: White text on white background
Good: White text with black outline
```

### ❌ Mistake 4: Obstructing Content
```
Bad: Subtitle covers important UI elements
Good: Move subtitle to top or reduce size
```

### ❌ Mistake 5: Inconsistent Style
```
Bad: Mixing font sizes, colors, positions
Good: Consistent style throughout
```

## References

- [SRT Format Specification](https://en.wikipedia.org/wiki/SubRip)
- [Subtitle Burn-in with FFmpeg](https://trac.ffmpeg.org/wiki/Subtitle)
- [Aegisub Documentation](https://aegisub.org/docs/)

## Version History

### 2026-01-27
- Initial documentation
- Added character limits
- Added visual design guidelines
- Added SRT format
- Added style variations
- Added timing guidelines
