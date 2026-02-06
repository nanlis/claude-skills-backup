# Speech Error Detection Methodology

## Overview
This document provides the methodology for detecting speech errors in Chinese oral videos, including filler words, repetitions, replacements, and stutters.

## Error Types

### 1. Repetition Errors (重复型)
**Definition:** Repeating one or more words unnecessarily

**Examples:**
- `拉满新拉满` → Should be `拉满新`
- `今天今天今天` → Should be `今天`
- `就是就是` → Should be `就是`

**Detection Pattern:**
```python
# Look for consecutive identical characters
def detect_repetition(text, tokens):
    errors = []
    for i in range(len(tokens) - 1):
        if tokens[i] == tokens[i+1]:
            errors.append({
                'type': 'repetition',
                'position': i,
                'text': tokens[i],
                'correct': tokens[i]
            })
    return errors
```

**Deletion Strategy:**
- Keep only one instance
- Delete the duplicate(s)
- Example: `拉满新拉满` → Delete "新" → Keep `拉满拉满`

### 2. Replacement Errors (替换型)
**Definition:** Saying wrong word, then correcting it

**Examples:**
- `AI就是AI就会` → Should be `AI就会`
- `打开设置打开文件` → Should be `打开文件`
- `点击这里点击那里` → Should be `点击那里`

**Detection Pattern:**
```python
# Look for A-B-A pattern (wrong-correct-wrong)
def detect_replacement(text, tokens):
    errors = []
    for i in range(len(tokens) - 2):
        if tokens[i] == tokens[i+2] and tokens[i] != tokens[i+1]:
            errors.append({
                'type': 'replacement',
                'position': i,
                'wrong': tokens[i],
                'correct': tokens[i+1],
                'full': f"{tokens[i]}{tokens[i+1]}{tokens[i+2]}"
            })
    return errors
```

**Deletion Strategy:**
- Delete the **complete first version**
- Keep the corrected version
- Example: `AI就是AI就会` → Delete "AI就是" → Keep `AI就会`

### 3. Stutter Errors (卡顿型)
**Definition:** Repeating part of a word or syllable

**Examples:**
- `听会会` → Should be `听会`
- `点这这里` → Should be `点这里`
- `打打开` → Should be `打开`

**Detection Pattern:**
```python
# Look for partial repetition within a word
def detect_stutter(text, tokens):
    errors = []
    for i in range(len(tokens) - 1):
        # Check if tokens[i] is a prefix of tokens[i+1]
        if len(tokens[i]) < len(tokens[i+1]) and \
           tokens[i+1].startswith(tokens[i]):
            errors.append({
                'type': 'stutter',
                'position': i,
                'repeated': tokens[i],
                'full_word': tokens[i+1]
            })
    return errors
```

**Deletion Strategy:**
- Delete the first repeated part
- Keep the complete word
- Example: `听会会` → Delete first "会" → Keep `听会`

### 4. Filler Words (语气词)
**Definition:** Non-essential words used for thinking or transition

**Common Fillers:**
- 嗯 (ng) - thinking sound
- 啊 (ah) - transition
- 哎 (ai) - surprise/attention
- 诶 (ei) - questioning
- 呃 (e) - hesitation
- 那个 (nà ge) - filler phrase

**Detection Pattern:**
```python
# Look for known filler words
FILLER_WORDS = ['嗯', '啊', '哎', '诶', '呃', '那个', '就是说', '其实']

def detect_filler(tokens):
    errors = []
    for i, token in enumerate(tokens):
        if token in FILLER_WORDS:
            errors.append({
                'type': 'filler',
                'position': i,
                'word': token
            })
    return errors
```

**Deletion Strategy:**
- **Critical:** Delete from `prev_word_end` to `next_word_start`
- **Never** delete just the filler word's timestamp
- Example: `我们【嗯】今天` → Delete `(prev_end-next_start)` → Keep `我们今天`

### 5. Silence Detection (静音)
**Definition:** Pauses ≥1s in speech

**Detection Pattern:**
```python
# Look for gaps in timestamps
def detect_silence(timestamps, threshold=1.0):
    silences = []
    for i in range(len(timestamps) - 1):
        gap = timestamps[i+1]['start'] - timestamps[i]['end']
        if gap >= threshold:
            silences.append({
                'type': 'silence',
                'start': timestamps[i]['end'],
                'end': timestamps[i+1]['start'],
                'duration': gap
            })
    return silences
```

**Deletion Strategy:**
- Delete entire silence segment
- Example: `(1.5-3.0)` → Delete 1.5s of silence

## Timestamp-Driven Processing

### Why Timestamp-Driven?
Traditional approach: Search for text → Find timestamps
**Problem:** Text search is unreliable (typos, variations, context)

**Better approach:** Use timestamps directly from transcription
**Benefit:** 100% accurate, no searching needed

### Process Flow

#### Step 1: Transcription
```python
result = model.generate(input=video_path)
transcript = {
    'text': result[0]['text'],
    'timestamps': result[0]['timestamp'],  # [start, end] for each character
    'tokens': tokenize(result[0]['text'])
}
```

#### Step 2: Error Detection
```python
errors = []

# Detect all error types
errors.extend(detect_repetition(transcript['tokens']))
errors.extend(detect_replacement(transcript['tokens']))
errors.extend(detect_stutter(transcript['tokens']))
errors.extend(detect_filler(transcript['tokens']))
errors.extend(detect_silence(transcript['timestamps']))
```

#### Step 3: Calculate Deletion Timestamps
For each error, calculate exact timestamps to delete:

**Repetition:**
```python
# "拉满新拉满" - delete "新"
# Find timestamp of "新"
char_index = find_char_index(transcript['text'], '新')
start = transcript['timestamps'][char_index][0]
end = transcript['timestamps'][char_index][1]
```

**Replacement:**
```python
# "AI就是AI就会" - delete "AI就是"
# Find timestamps of "A", "I", "就", "会"
start = transcript['timestamps'][0][0]  # "A"
end = transcript['timestamps'][3][1]    # "会"
```

**Filler:**
```python
# "我们【嗯】今天" - delete from prev end to next start
prev_end = transcript['timestamps'][prev_index][1]
next_start = transcript['timestamps'][next_index][0]
```

#### Step 4: Generate Review稿
```markdown
## 口误（N处）
- [ ] 1. `(1.23-1.45)` 删"错误文本" → 保留"正确文本"

## 语气词（N处）
- [ ] 1. `(2.34-2.56)` 删"嗯" 上下文: 我们【嗯】今天

## 静音（N处）
- [ ] 1. `(3.45-4.20)` 静音0.75s
```

## Edge Cases & Special Handling

### 1. Long Time Spans (>2s)
**Rule:** If error time span > 2s, there must be silence

**Example:**
```
"拉满新" (0.5-1.0) + 静音 (1.0-7.0) + "拉满" (7.0-7.5)
Total span: 7.0s
```

**Action:** Split into two deletion tasks
1. Delete "新" (0.5-1.0)
2. Delete silence (1.0-7.0)
3. Delete "拉满" (7.0-7.5) - wait, this is wrong

**Correction:** For "拉满新拉满", only delete "新" (0.5-1.0)
The silence is separate, may or may not be deleted

### 2. Multiple Errors in Sequence
**Example:** `我们【嗯】【啊】今天`

**Action:** Combine into single deletion
- Start: prev_word_end (我们 end)
- End: next_word_start (今天 start)
- Delete: `(我们_end - 今天_start)`

### 3. Partial Word Deletion
**Example:** `点这这里` → Delete first "这"

**Action:**
1. Find timestamp of first "这"
2. Delete only that character
3. Keep second "这" and "里"

### 4. Overlapping Errors
**Example:** `AI就是就是AI就会`

**Analysis:**
- "就是就是" → repetition
- "AI就是AI就会" → replacement

**Action:** Handle replacement first (larger scope)
- Delete "AI就是AI" (0-4)
- Keep "就会" (4-6)

## Review稿 Format

### Required Structure
```markdown
## 口误（N处）
- [ ] 1. `(start-end)` 删"错误文本" → 保留"正确文本"
- [ ] 2. `(start-end)` 删"错误文本" → 保留"正确文本"

## 语气词（N处）
- [ ] 1. `(prev_end-next_start)` 删"嗯" 上下文: XX【嗯】YY

## 静音（N处）
- [ ] 1. `(start-end)` 静音Xs
- [ ] 2. `(start-end)` 静音Xs
```

### Timestamp Format
- **Exact:** `(1.234-5.678)`
- **Precision:** 3 decimal places
- **Order:** start-end (chronological)

### Context for Fillers
Always show context:
```
上下文: 我们【嗯】今天
```
Not just:
```
删"嗯"
```

## Validation Checklist

### Before Generating Review稿
- [ ] All timestamps are sequential
- [ ] No overlapping timestamps
- [ ] Time spans are reasonable (<10s per item)
- [ ] Error types are correctly classified

### After Generating Review稿
- [ ] Every item has timestamp
- [ ] Every item has clear deletion instruction
- [ ] Fillers have context shown
- [ ] Silence has duration noted
- [ ] Format is consistent

## Common Mistakes to Avoid

### ❌ Mistake 1: Deleting Only Filler Word Timestamp
**Wrong:** Delete `(2.34-2.56)` for "嗯" in "我们嗯今天"
**Result:** Creates gap in audio

**Correct:** Delete `(我们_end-今天_start)` for entire span

### ❌ Mistake 2: Deleting Wrong Part of Replacement
**Wrong:** Delete "就是" in "AI就是AI就会"
**Result:** Keeps "AI" twice

**Correct:** Delete "AI就是" (first complete version)

### ❌ Mistake 3: Not Checking Time Spans
**Wrong:** Treat 7s span as single error
**Result:** May delete too much

**Correct:** Check if >2s, split if needed

### ❌ Mistake 4: Searching Text After Transcription
**Wrong:** Search for "拉满新" in video
**Result:** Unreliable, time-consuming

**Correct:** Use timestamps from transcription

## Performance Tips

### For Long Videos
1. **Process in segments:** 30s chunks
2. **Batch error detection:** Process all error types together
3. **Cache results:** Save intermediate results

### For Real-time Feedback
1. **Use VAD:** Detect speech boundaries first
2. **Process incrementally:** Update as new speech arrives
3. **Show progress:** Update review稿 in real-time

## References

- [FunASR Error Detection Examples](https://github.com/alibaba-damo-academy/FunASR/tree/main/examples)
- [Chinese Speech Processing](https://speech-processing.github.io/)

## Version History

### 2026-01-27
- Initial documentation
- Added all error type detection methods
- Added timestamp-driven processing
- Added edge case handling
- Added review稿 format specification
