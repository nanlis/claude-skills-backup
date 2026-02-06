---
name: tweet-style-mimic
description: Extract writing style from target blogger's tweets/articles and generate high-quality mimic prompts. Supports OpenAI, Claude, Gemini, and other models. Can be used as a Claude Code Skill directly.
license: MIT
metadata:
  version: 1.0.0
  author: Style Mimic Team
  category: style-analysis
  domain: writing-style-extraction
  updated: 2026-01-27
  python-tools: auto_distill.py, mcp_server.py
  frameworks: openai, anthropic, google-generativeai, mcp
---

# Tweet Style Mimic

Extract writing style from target blogger's tweets/articles and generate high-quality mimic prompts for AI imitation.

## Keywords

style analysis, writing style, mimic, prompt generation, persona, distillation, tweet analysis, linguistic analysis, anti-AI rules

## Quick Start

### Basic Usage
```bash
./mimic tweets.csv
```
Analyzes the file and generates `persona_prompt.md`.

### Specify Model
```bash
./mimic tweets.csv --provider anthropic --model claude-3-5-sonnet-20240620
```

### Direct Python Call
```bash
python3 auto_distill.py my_tweets.txt --output my_style.md
```

## Core Workflows

### 1. Style Extraction Process

**Input:** Text file (txt/csv/json) containing target blogger's content
**Output:** `persona_prompt.md` - A System Prompt ready for AI imitation

**Process:**
```
1. Read input file (txt/csv/json)
   ↓
2. Extract text content
   ↓
3. Call LLM for style analysis (using Meta-Prompt)
   ↓
4. Generate standardized System Prompt
   ↓
5. Save as persona_prompt.md
```

### 2. Meta-Prompt Analysis

The skill uses a specialized Meta-Prompt that instructs an LLM to act as a linguistic analyst:

**Analysis Criteria:**
- **Visual Structure**: Line breaks, spacing, paragraph structure
- **Sentence Structure**: Fragmentation, run-on sentences, flow
- **Tone & Vocabulary**: Keywords, slang, taboo words
- **Anti-AI Rules**: Forbidden phrases (e.g., "In conclusion", "I hope this helps")
- **Few-Shot Examples**: 3-4 examples derived from input text

### 3. Output Format

The generated `persona_prompt.md` contains:

#### Role Definition
```markdown
# Role: [Archetype Name]
```

#### Core Persona
```markdown
## Core Persona
- Pragmatic, anxious, humorous
- Prefers short sentences
- ...
```

#### Writing Style Guidelines
```markdown
## Writing Style Guidelines

### Visual Structure
- Line breaks: Almost every sentence gets its own line
- Paragraph separation: Double line breaks

### Tone & Vocabulary
- Keywords: [List of catchphrases]
- Emotional punctuation: [Punctuation habits]

### Anti-AI Rules
- 🚫 Forbidden: "In conclusion", "I hope this helps"
- 🚫 Forbidden: Textbook-style explanations
- 🚫 Forbidden: Overly complete written grammar
```

#### Few-Shot Examples
```markdown
## Few-Shot Examples
Context: [Example 1]
Response: [Style-matched response]

Context: [Example 2]
Response: [Style-matched response]
```

## Technical Requirements

### Dependencies
```bash
pip install openai anthropic google-generativeai python-dotenv pandas mcp
```

### Environment Variables
Create a `.env` file or set environment variables:

```env
# OpenAI
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o

# Anthropic
ANTHROPIC_API_KEY=sk-ant-api03-...
ANTHROPIC_MODEL=claude-3-5-sonnet-20240620

# Google
GOOGLE_API_KEY=AI...
GOOGLE_MODEL=gemini-1.5-pro

# Default
DEFAULT_PROVIDER=openai
DEFAULT_MODEL=gpt-4o
```

## Input File Formats

### Supported Formats
| Format | Description | Example |
|--------|-------------|---------|
| `.txt` | Plain text, tweets separated by blank lines | See below |
| `.csv` | CSV with text/content column | See below |
| `.json` | Array or object, extract text/content/tweet fields | See below |

### TXT Format
```
今天天气真好！

烦死了，又堵车

哇！这个新功能太棒了！
```

### CSV Format
```csv
text,created_at
"今天天气真好！","2024-01-01"
"烦死了，又堵车","2024-01-02"
```

**Supported columns:** `text`, `content`, `tweet`, `body`, `message`, `full_text`

### JSON Format
```json
[
  {"text": "今天天气真好！", "date": "2024-01-01"},
  {"text": "烦死了，又堵车", "date": "2024-01-02"}
]
```

## Data Quality Requirements

### Recommended: 500-2000 Characters
**Must Include:**
- ✅ **Emotional Expression**: Complaints, complaints, excitement (shows tone)
- ✅ **Short Replies**: Brief responses to comments (shows daily habits)
- ✅ **Exclusive Jargon**: Circle-specific terms or catchphrases

**Avoid:**
- ❌ Overly formal announcements
- ❌ Reposted news headlines

## Usage Examples

### Example 1: Basic Usage
```bash
# Analyze tweets
./mimic tweets.csv

# Output: persona_prompt.md
```

### Example 2: Use Claude for Analysis
```bash
./mimic my_tweets.txt --provider anthropic --model claude-3-5-sonnet-20240620
```

### Example 3: Specify Output File
```bash
./mimic tweets.csv --output wangdefou_style.md
```

### Example 4: Direct Python Call
```bash
python3 auto_distill.py my_tweets.txt --output my_style.md
```

### Example 5: Batch Analysis
```bash
for file in *.csv; do
  ./mimic "$file" --output "${file%.csv}_persona.md"
done
```

### Example 6: Model Comparison
```bash
# GPT Analysis
./mimic tweets.csv --provider openai --output gpt_result.md

# Claude Analysis
./mimic tweets.csv --provider anthropic --output claude_result.md

# Compare
diff gpt_result.md claude_result.md
```

## MCP Server Integration

### Start MCP Server
```bash
python3 mcp_server.py
```

### Use in Claude Code
Once the MCP server is running, you can directly say in Claude Code:
- "Analyze the style of tweets.csv"
- "Use Claude to analyze my_tweets.txt"

The MCP server provides tools that Claude Code can call automatically.

## Command Reference

### ./mimic (Recommended)
```bash
./mimic [file] [options]

Options:
--provider <provider>  # openai / anthropic / google
--model <model>        # Model name
--output <file>        # Output filename
```

**Features:**
- Automatic environment configuration
- Automatic dependency installation
- Interactive prompts
- Recommended for beginners

### auto_distill.py
```bash
python3 auto_distill.py <file> [options]

Options:
--provider <provider>  # openai / anthropic / google
--model <model>        # Model name
--output <file>        # Output filename
--key <api_key>        # API key (optional)
```

**Features:**
- Direct execution, no wrapper
- Suitable for script calls
- Requires manual environment configuration

### MCP Server
```bash
python3 mcp_server.py
```

**Features:**
- Provides MCP tools
- Called by Claude Desktop/Code
- Requires MCP client configuration

## Best Practices

### 1. Data Quality First
- Collect 1000+ characters of real corpus
- Include various emotional scenarios
- Preserve colloquial expressions

### 2. Model Selection
| Model | Characteristics | Use Case |
|-------|----------------|----------|
| **GPT-4o** | Balanced, fast | General analysis |
| **Claude 3.5** | Detailed analysis, high quality | Fine-grained style extraction |
| **Gemini 1.5** | Cost-effective | Large-scale processing |

### 3. Result Validation
- After generation, have AI write a few paragraphs in this style
- Check if it meets expectations
- If not satisfied, adjust data and re-analyze

### 4. Version Control
```bash
# Version 1
./mimic tweets.csv --output v1.md

# After data adjustment
./mimic tweets_v2.csv --output v2.md

# Compare
diff v1.md v2.md
```

## Installation Process

### 1. Install Dependencies
```bash
pip install openai anthropic google-generativeai python-dotenv pandas mcp
```

### 2. Configure Environment
```bash
# Option 1: Use ./mimic (recommended)
./mimic
# Will prompt for API keys and create .env

# Option 2: Manual configuration
cp .env.example .env
# Edit .env and fill in API keys
```

### 3. Make Script Executable (if needed)
```bash
chmod +x ./mimic
```

## Common Issues & Solutions

### Q1: ./mimic not found
**Solution:**
```bash
chmod +x ./mimic
```

### Q2: Python virtual environment not created
**Solution:**
```bash
# ./mimic creates it automatically, or manually:
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

### Q3: Missing API Key
**Solution:**
```bash
# ./mimic will prompt for it
# Or manually edit .env file
```

### Q4: Dependencies not installed
**Solution:**
```bash
./venv/bin/pip install -r requirements.txt
# Or
pip install -r requirements.txt
```

### Q5: File format not supported
**Solution:**
```bash
# Ensure file extension is correct (.txt/.csv/.json)
# Check content format meets requirements
```

## Style Analysis Methodology

### 4-Step Process
1. **Data Collection**: 500-2000 character corpus
2. **Style Analysis**: Meta-Prompt for AI analysis
3. **Prompt Construction**: Fill in standard template
4. **De-AIification**: Negative constraints + colloquial patches

### Key Techniques
- **Visual Line Breaks**: Almost every sentence gets its own line
- **Colloquial Fragments**: Allow incomplete sentences
- **Tone Word Injection**: Force inclusion of specific tone words
- **Anti-AI Rules**: Explicitly forbid common AI phrases

## Output Example

### Input (tweets.csv)
```csv
text
"妈哎，今天又堵车了"
"烦死了，这破代码"
"哇！这个新功能太棒了！"
```

### Output (persona_prompt.md)
```markdown
# Role: 焦虑吐槽系开发者

## Core Persona
- 务实、焦虑、略带幽默
- 喜欢用短句和感叹号
- 对日常琐事敏感

## Writing Style Guidelines

### Visual Structure
- 每句话独立一行
- 使用双换行分隔段落

### Tone & Vocabulary
- 关键词：妈哎、烦死了、哇！
- 情绪标点：大量使用感叹号和省略号

### Anti-AI Rules
- 🚫 禁止：使用"总而言之"
- 🚫 禁止：教科书式解释
- 🚫 禁止：过于正式的表达

## Few-Shot Examples
Context: 早上通勤
Response: 妈哎，今天又堵车了...

Context: 调试代码
Response: 烦死了，这破代码...

Context: 发现好东西
Response: 哇！这个新功能太棒了！
```

## Advanced Usage

### Batch Processing Multiple Bloggers
```bash
for file in *.csv; do
  ./mimic "$file" --output "${file%.csv}_persona.md"
done
```

### Model Comparison
```bash
# GPT Analysis
./mimic tweets.csv --provider openai --output gpt_analysis.md

# Claude Analysis
./mimic tweets.csv --provider anthropic --output claude_analysis.md

# Compare Results
diff gpt_analysis.md claude_analysis.md
```

### MCP Integration with Claude Code
```bash
# Start MCP Server
python3 mcp_server.py

# In Claude Code, directly say:
# "Analyze the style of tweets.csv"
# "Use Claude to analyze my_tweets.txt"
```

## References

- `STYLE_MIMIC_SKILL_GUIDE.md` - Detailed methodology guide
- `CLAUDE.md` - Original project guide
- `requirements.txt` - Python dependencies

## License

MIT License
