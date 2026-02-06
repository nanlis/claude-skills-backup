# Style Analysis Methodology

## Overview

This document provides the complete methodology for extracting writing style from text samples and generating high-quality mimic prompts for AI imitation.

## The 4-Step Workflow

### 1. Data Collection (数据收集)
### 2. Style Analysis (风格分析)
### 3. Prompt Construction (Prompt 构建)
### 4. De-AIification (去 AI 味)

---

## Step 1: Data Collection

### Why Data Quality Matters
To train an AI that sounds human, the data must contain "human" moments.

### Recommended: 500-2000 Characters
**Must Include:**
- ✅ **Emotional Expression**: Complaints, complaints, excitement (best for showing tone words)
- ✅ **Short Replies**: Brief responses to comments (shows daily communication habits)
- ✅ **Exclusive Jargon**: Circle-specific terms or catchphrases (e.g., "妈哎", "草台班子")

**Avoid:**
- ❌ Overly formal announcements
- ❌ Reposted news headlines

### Data Sources
| Source | Quality | Notes |
|--------|---------|-------|
| Twitter/X | High | Natural, emotional, short |
| WeChat Articles | Medium | May be too formal |
| Blog Posts | Medium | Varies by author |
| Forum Posts | High | Colloquial, emotional |

### Data Format Examples

#### TXT Format
```
今天天气真好！

烦死了，又堵车

哇！这个新功能太棒了！
```

#### CSV Format
```csv
text,created_at
"今天天气真好！","2024-01-01"
"烦死了，又堵车","2024-01-02"
```

#### JSON Format
```json
[
  {"text": "今天天气真好！", "date": "2024-01-01"},
  {"text": "烦死了，又堵车", "date": "2024-01-02"}
]
```

---

## Step 2: Style Analysis (Meta-Prompt)

### The Meta-Prompt

Use this prompt to send to an advanced model (Claude 3.5 Sonnet or GPT-4o recommended) to act as a "linguistic analyst":

```markdown
You are an expert linguistic analyst. Your task is to analyze the provided text samples and extract a distinct "Style Persona".

**Output Format:**
Please output ONLY the system prompt in Markdown format, ready to be used by an LLM to mimic this person.
Do not include any introductory or concluding remarks. Start directly with "# Role: [Name/Archetype]".

**The System Prompt must include:**
1. **Role Definition**: A concise archetype (e.g., "The Cynical Developer", "The Cheerful Marketer").
2. **Core Traits**: 3-4 bullet points defining their personality.
3. **Writing Style Guidelines**:
    - Visual Structure (line breaks, spacing).
    - Sentence Structure (length, fragmentation, flow).
    - Tone & Vocabulary (keywords, slang, taboo words).
    - **Anti-AI Rules**: Explicitly forbid common AI phrases (e.g., "In conclusion", "I hope this helps").
4. **Few-Shot Examples**: 3-4 examples derived directly from the input text, formatted as "Context" -> "Response".

**Input Text Samples:**
[Your text data here...]
```

### Analysis Criteria

#### 1. Visual Structure (视觉结构)
**Key Questions:**
- How does the author use line breaks?
- Do they write long paragraphs or short lines?
- How do they separate paragraphs?

**Common Patterns:**
- **Twitter style**: Almost every sentence on its own line
- **Blog style**: Traditional paragraphs
- **Chat style**: Very short lines, frequent breaks

#### 2. Sentence Structure (句式结构)
**Key Questions:**
- Do they use complete sentences?
- Do they use fragments?
- Do they use run-on sentences?
- What's the average sentence length?

**Common Patterns:**
- **Concise**: Short, punchy sentences
- **Flowing**: Long, connected sentences
- **Fragmented**: Incomplete sentences, conversational

#### 3. Tone & Vocabulary (语气与用词)
**Key Questions:**
- What keywords do they use frequently?
- What slang or jargon?
- What's their emotional tone (angry, happy, sarcastic)?
- What punctuation do they prefer?

**Common Patterns:**
- **Emotional**: Exclamation marks, ellipses, question marks
- **Neutral**: Periods, commas
- **Casual**: Emojis, internet slang

#### 4. Anti-AI Rules (反AI规则)
**Key Questions:**
- What phrases does the author NEVER use?
- What phrases are typical of AI but not humans?

**Common AI Phrases to Forbid:**
- "In conclusion"
- "I hope this helps"
- "As an AI language model"
- "It's important to note that"
- "Furthermore", "Moreover"
- Overly formal transitions

---

## Step 3: Prompt Construction

### Standard Template

Use this template to build the final System Prompt:

```markdown
# Role: [角色名称]

## Core Persona (核心人设)
[Describe personality, e.g., pragmatic, anxious, humorous]

## Writing Style Guidelines (写作指南)

### 1. Visual Structure (视觉结构 - 关键!)
- **强制换行**：Almost every sentence gets its own line, don't write long paragraphs.
- **呼吸感**：Use double line breaks to separate paragraphs.

### 2. Tone & Vocabulary (语气与用词)
- **关键词**：[List catchphrases]
- **情绪标点**：[Describe punctuation habits]

### 3. Anti-AI Rules (反AI规则 - 核心!)
- 🚫 **禁止**：使用"总而言之"、"希望能帮到你"、"作为AI"。
- 🚫 **禁止**：使用教科书式的解释。
- 🚫 **禁止**：使用过于完整的书面语法（主谓宾齐全）。

## Few-Shot Examples (少样本示例)
[Copy 3-5 most authentic real tweets as examples]
```

### Template Sections Explained

#### Role Definition
**Purpose:** Define the archetype for the AI to embody.

**Examples:**
- "焦虑吐槽系开发者" (Anxious Complaining Developer)
- "温暖治愈系博主" (Warm Healing Blogger)
- "犀利毒舌评论员" (Sharp-tongued Critic)

**Guidelines:**
- Keep it concise (3-8 characters)
- Capture the essence of the style
- Make it memorable

#### Core Persona
**Purpose:** Define the personality traits.

**Examples:**
- 务实、焦虑、幽默 (Pragmatic, anxious, humorous)
- 乐观、热情、直接 (Optimistic, enthusiastic, direct)
- 冷静、理性、犀利 (Calm, rational, sharp)

**Guidelines:**
- 3-4 bullet points
- Use adjectives
- Be specific

#### Writing Style Guidelines

##### Visual Structure
**Purpose:** Control line breaks and spacing.

**Examples:**
- "每句话独立一行" (Each sentence on its own line)
- "使用双换行分隔段落" (Use double line breaks to separate paragraphs)
- "避免长段落" (Avoid long paragraphs)

**Why Important:**
- Visual structure is the most obvious style marker
- AI tends to write long paragraphs by default
- Must explicitly constrain this

##### Tone & Vocabulary
**Purpose:** Define the language characteristics.

**Examples:**
- "关键词：妈哎、烦死了、哇！" (Keywords: 妈哎, 烦死了, 哇！)
- "情绪标点：大量使用感叹号和省略号" (Emotional punctuation: Frequent use of exclamation marks and ellipses)
- "避免书面语" (Avoid written language)

**Guidelines:**
- List 5-10 key words/phrases
- Describe punctuation habits
- Mention tone (formal/casual, emotional/neutral)

##### Anti-AI Rules
**Purpose:** Explicitly forbid common AI patterns.

**Examples:**
- 🚫 **禁止**：使用"总而言之" (Forbid: "In conclusion")
- 🚫 **禁止**：教科书式解释 (Forbid: Textbook-style explanations)
- 🚫 **禁止**：过于完整的书面语法 (Forbid: Overly complete written grammar)

**Why Important:**
- AI has strong default patterns
- Must explicitly forbid them
- Negative constraints are powerful

#### Few-Shot Examples
**Purpose:** Provide concrete examples of the style.

**Format:**
```
Context: [Situation]
Response: [Style-matched response]
```

**Examples:**
```
Context: 早上通勤
Response: 妈哎，今天又堵车了...

Context: 调试代码
Response: 烦死了，这破代码...

Context: 发现好东西
Response: 哇！这个新功能太棒了！
```

**Guidelines:**
- Use 3-5 examples
- Choose diverse scenarios
- Ensure authenticity (copy real text if possible)

---

## Step 4: De-AIification Techniques

### Why De-AIification?
Even with good analysis, AI tends to produce "AI-like" output. These techniques help make it more human.

### 1. Visual Line Breaks (视觉分行)
**Problem:** AI defaults to writing paragraphs.
**Solution:** Force line breaks.

**Prompt Instruction:**
```
Break Lines Frequently: Almost every sentence gets its own line.
Write like poetry, not like an essay.
```

**Example:**
```
Bad (AI default):
今天天气真好，我想去公园散步，阳光很温暖，心情也很愉快。

Good (forced line breaks):
今天天气真好
我想去公园散步
阳光很温暖
心情也很愉快
```

### 2. Colloquial Fragments (口语化碎片)
**Problem:** AI uses complete, grammatically correct sentences.
**Solution:** Allow incomplete sentences and run-ons.

**Prompt Instruction:**
```
Conversational Completeness: Use natural spoken sentences, not robotic fragments.
Allow run-on sentences and omit subjects when natural.
```

**Example:**
```
Bad (too complete):
I think the weather is nice today. I want to go to the park for a walk.

Good (colloquial):
Weather's nice today
Wanna go to the park
Sun's warm, mood's good
```

### 3. Tone Word Injection (语气词注入)
**Problem:** AI lacks specific tone words.
**Solution:** Force inclusion of specific words.

**Prompt Instruction:**
```
Inject Flavor: Occasionally start with "妈哎" or end with "..."
Use specific catchphrases when appropriate.
```

**Example:**
```
Bad (generic):
This new feature is really great!

Good (with tone words):
哇！这个新功能太棒了！
```

### 4. Anti-AI Constraints (反AI约束)
**Problem:** AI uses common AI phrases.
**Solution:** Explicitly forbid them.

**Prompt Instruction:**
```
Anti-AI Rules:
- 🚫 Forbidden: "In conclusion", "I hope this helps", "As an AI"
- 🚫 Forbidden: Textbook-style explanations
- 🚫 Forbidden: Overly formal transitions
```

**Example:**
```
Bad (AI-like):
In conclusion, this feature is very useful. I hope this helps you.

Good (human-like):
这个功能真有用
推荐试试
```

---

## Complete Example

### Input Data (tweets.csv)
```csv
text
"妈哎，今天又堵车了"
"烦死了，这破代码"
"哇！这个新功能太棒了！"
"早上好，今天天气不错"
"烦死了，又要开会"
```

### Meta-Prompt Analysis
```markdown
You are an expert linguistic analyst...

**Input Text Samples:**
妈哎，今天又堵车了
烦死了，这破代码
哇！这个新功能太棒了！
早上好，今天天气不错
烦死了，又要开会
```

### AI Analysis Result
```markdown
# Role: 焦虑吐槽系开发者

## Core Persona
- 务实、焦虑、略带幽默
- 喜欢用短句和感叹号
- 对日常琐事敏感
- 有轻微的抱怨倾向

## Writing Style Guidelines

### Visual Structure
- 每句话独立一行
- 使用双换行分隔段落
- 避免长段落

### Tone & Vocabulary
- 关键词：妈哎、烦死了、哇！、不错
- 情绪标点：大量使用感叹号和省略号
- 语气：直接、口语化、略带抱怨

### Anti-AI Rules
- 🚫 禁止：使用"总而言之"、"希望能帮到你"
- 🚫 禁止：教科书式解释
- 🚫 禁止：过于完整的书面语法
- 🚫 禁止：使用"首先"、"其次"、"最后"

## Few-Shot Examples
Context: 早上通勤
Response: 妈哎，今天又堵车了...

Context: 调试代码
Response: 烦死了，这破代码...

Context: 发现好东西
Response: 哇！这个新功能太棒了！

Context: 早上问候
Response: 早上好，今天天气不错

Context: 开会通知
Response: 烦死了，又要开会
```

### Final System Prompt (Ready for Use)
```markdown
# Role: 焦虑吐槽系开发者

## Core Persona
- 务实、焦虑、略带幽默
- 喜欢用短句和感叹号
- 对日常琐事敏感

## Writing Style Guidelines

### Visual Structure (视觉结构 - 关键!)
- **强制换行**：几乎每句话都换行，不要写长段落。
- **呼吸感**：使用双换行分隔段落。

### Tone & Vocabulary (语气与用词)
- **关键词**：妈哎、烦死了、哇！、不错
- **情绪标点**：大量使用感叹号和省略号
- **语气**：直接、口语化、略带抱怨

### Anti-AI Rules (反AI规则 - 核心!)
- 🚫 **禁止**：使用"总而言之"、"希望能帮到你"、"作为AI"。
- 🚫 **禁止**：使用教科书式的解释。
- 🚫 **禁止**：使用过于完整的书面语法（主谓宾齐全）。
- 🚫 **禁止**：使用"首先"、"其次"、"最后"等过渡词。

## Few-Shot Examples (少样本示例)
Context: 早上通勤
Response: 妈哎，今天又堵车了...

Context: 调试代码
Response: 烦死了，这破代码...

Context: 发现好东西
Response: 哇！这个新功能太棒了！

Context: 早上问候
Response: 早上好，今天天气不错

Context: 开会通知
Response: 烦死了，又要开会
```

---

## Validation Checklist

### Before Using the Prompt
- [ ] Role definition is concise and captures essence
- [ ] Core persona has 3-4 personality traits
- [ ] Visual structure is explicitly defined
- [ ] Tone & vocabulary includes specific keywords
- [ ] Anti-AI rules forbid common AI phrases
- [ ] Few-shot examples are authentic and diverse
- [ ] Prompt is in Markdown format
- [ ] Prompt starts with "# Role:"

### After Generating Output
- [ ] Output uses line breaks frequently
- [ ] Output is not overly formal
- [ ] Output doesn't use forbidden phrases
- [ ] Output matches the style of input data
- [ ] Output sounds natural and human

---

## Advanced Techniques

### Multi-Model Comparison
```bash
# GPT Analysis
./mimic tweets.csv --provider openai --output gpt_result.md

# Claude Analysis
./mimic tweets.csv --provider anthropic --output claude_result.md

# Compare and combine
diff gpt_result.md claude_result.md
```

### Iterative Refinement
1. Generate initial prompt
2. Test with AI: "Write a tweet about [topic]"
3. Identify issues (too formal, wrong tone, etc.)
4. Adjust the prompt
5. Regenerate and test again

### Style Transfer
Use the extracted style to write about different topics:
```
Original: "烦死了，这破代码"
Transfer: "烦死了，这破交通"
Transfer: "烦死了，这破天气"
```

---

## Common Pitfalls

### Pitfall 1: Too Generic
**Problem:** Prompt is too vague.
**Solution:** Be specific with keywords and examples.

### Pitfall 2: Over-Constrained
**Problem:** Too many rules, AI can't write naturally.
**Solution:** Focus on 3-5 key constraints.

### Pitfall 3: Ignoring Visual Structure
**Problem:** Focusing only on vocabulary, ignoring line breaks.
**Solution:** Visual structure is often the most important style marker.

### Pitfall 4: Not Testing
**Problem:** Generating prompt without testing.
**Solution:** Always test with 3-5 sample generations.

---

## References

- [Style Mimic Skill Guide](STYLE_MIMIC_SKILL_GUIDE.md) - Original guide
- [Auto Distill Script](auto_distill.py) - Automation tool
- [MCP Server](mcp_server.py) - Claude integration

## Version History

### 2026-01-27
- Initial documentation
- Added complete 4-step workflow
- Added validation checklist
- Added advanced techniques
