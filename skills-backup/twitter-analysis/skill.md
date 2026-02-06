---
name: twitter-analysis
description: Twitter data analysis toolkit for extracting tweets, analyzing prompt-related content, debugging data issues, and performing life game system analysis. Includes scripts for tweet extraction, content analysis, and data debugging.
license: MIT
metadata:
  version: 1.0.0
  author: Twitter Analysis Tools
  category: data-analysis
  domain: twitter-data
  updated: 2026-01-27
  python-tools: extract_tweets.py
  javascript-tools: check_prompt_work.js, debug_tweets.js, life_game_analysis.js
---

# Twitter Analysis Toolkit

A comprehensive toolkit for analyzing Twitter data, including tweet extraction, content analysis, debugging, and life game system analysis.

## Keywords

Twitter, data analysis, tweet extraction, prompt analysis, content analysis, data debugging, life game system, social media analytics

## Quick Start

### Extract Tweets
```bash
python extract_tweets.py
```
Extracts and displays recent tweets from your Twitter data export.

### Check Prompt-Related Work
```bash
node check_prompt_work.js
```
Analyzes Twitter data for prompt-related content and themes.

### Debug Twitter Data
```bash
node debug_tweets.js
```
Debug script to check file content and regex patterns.

### Life Game System Analysis
```bash
node life_game_analysis.js
```
Comprehensive analysis of Twitter data for personal system building.

## Core Capabilities

### 1. Tweet Extraction (extract_tweets.py)

**Purpose:** Extract and display tweets from Twitter data export.

**Input:**
- Twitter data export file (`tweets.js`)
- Default path: `D:/下载/twitter-2026-01-14-.../data/tweets.js`

**Output:**
- Total tweet count
- Recent 20 tweets with:
  - Creation date
  - Tweet text
  - Likes and retweets

**Usage:**
```bash
python extract_tweets.py
```

**Output Example:**
```
总推文数: 1523

=== 最近20条推文 ===

1. Sat Jan 11 08:30:00 +0000 2026
   今天学习了新的AI工具，很有收获！
   ❤️ 12 | 🔁 3

2. Fri Jan 10 14:20:00 +0000 2026
   推荐一个好用的提示词工具...
   ❤️ 8 | 🔁 2
```

### 2. Prompt Work Checker (check_prompt_work.js)

**Purpose:** Analyze Twitter data for prompt-related content and themes.

**Features:**
- Keyword search (prompt, 提示词, 拆解, quote, 引用, 分析, 大佬, 学习)
- Theme analysis
- High engagement content identification
- Topic categorization

**Usage:**
```bash
node check_prompt_work.js
```

**Output Example:**
```
=== 检查提示词相关工作 ===

找到 47 条相关推文

=== 最近20条提示词相关推文 ===

1. 2026/1/11 - 提示词拆解专项分析完成，总结了6个关键步骤...
2. 2026/1/10 - 学习大佬的prompt工程方法...

=== 主题分析 ===
prompt工程: 12条
提示词拆解: 18条
引用学习: 10条
AI工具: 5条
其他: 2条

=== 高互动提示词推文 ===
1. 互动:45 - 提示词拆解的6个步骤...
2. 互动:38 - 学习大佬的prompt工程方法...
```

### 3. Data Debugger (debug_tweets.js)

**Purpose:** Debug Twitter data file and test regex patterns.

**Features:**
- File content inspection
- Multiple regex pattern testing
- Match validation
- Error handling

**Usage:**
```bash
node debug_tweets.js
```

**Output Example:**
```
Reading file: D:/下载/twitter-2026-01-14-.../data/tweets.js
File length: 1234567
First 200 chars: window.YTD.tweets.part0 = [...]

Pattern 1: MATCH
Pattern 2: MATCH
Pattern 3: NO MATCH
Pattern 4: MATCH
```

### 4. Life Game System Analysis (life_game_analysis.js)

**Purpose:** Comprehensive Twitter analysis for personal system building (6 groups of prompts).

**Features:**
- **Group 1: Personal Trait Modeling** - Identify 3-5 stable personality traits
- **Group 2: Motivation Source Analysis** - Find real motivation sources
- **Group 3: Life Goal Gamification** - Rewrite long-term goals as main quests
- **Group 4: Achievement System Design** - Design achievements for daily behaviors
- **Group 5: Reward System** - Design personalized rewards
- **Group 6: Anti-Abandonment Mechanism** - Design failure protection

**Usage:**
```bash
node life_game_analysis.js
```

**Output Example:**
```
=== 生活游戏系统 - Twitter数据分析 ===
总推文数: 1523
分析时间范围: 从最早到最新

=== 第一组：个人特质建模 ===
目标：识别3-5个最稳定、反复出现、很难改变的性格特质

内容主题分布:
  AI技术: 423条 (27.8%)
  社会评论: 189条 (12.4%)
  互动回复: 356条 (23.4%)
  转发分享: 234条 (15.4%)
  个人表达: 321条 (21.1%)

互动模式:
  平均互动值: 8.45
  高互动推文数: 234条 (15.4%)

语言风格分布:
  直接表达: 678条
  引用他人: 456条
  列表式: 123条
  疑问式: 89条
  感叹式: 177条

时间活跃度分析:
  最活跃时段: 20:00-21:00 (156条)
  最活跃日期: 周三 (267条)

=== 初步特质推断 ===
基于数据分析，可能的稳定特质:
1. 技术导向型 - 高频讨论AI技术，有教程倾向
2. 社会关注型 - 参与社会话题讨论，表达观点
3. 互动交流型 - 频繁回复他人，参与对话
4. 信息分享型 - 经常转发和推荐内容

=== 第二组：动力源分析 ===
目标：找到真实动力来源

高互动推文特征分析:
1. 互动:45 - 提示词拆解的6个步骤...
2. 互动:38 - 学习大佬的prompt工程方法...

高频词汇(反映兴趣点):
  "ai": 156次
  "提示词": 89次
  "学习": 78次
  "工具": 67次
  "教程": 56次

=== 第三组：人生目标游戏化 ===
目标：将长期目标改写成主线任务

月度活跃度趋势:
  2025-11: 123条
  2025-12: 189条
  2026-01: 234条

=== 第四组：成就系统设计 ===
目标：将日常行为设计成成就

日常行为统计:
  发推: 1523次
  互动: 812次
  分享: 234次
  原创: 477次
  高互动: 234次

=== 第五组：奖励系统 ===
目标：设计个人化奖励

各类型内容平均互动:
  技术分享: 423条, 平均互动 12.4
  观点表达: 189条, 平均互动 8.2
  互动回复: 356条, 平均互动 5.6
  转发分享: 234条, 平均互动 3.4

=== 第六组：防弃坑机制 ===
目标：设计失败保护

活跃天数: 234天
平均每日发推: 6.5条
最长连续活跃: 45天
最长间隔: 12天

=== 总结与建议 ===
基于Twitter数据的6组提示词分析已完成。
建议结合以上数据，填写6组提示词进行深度个人系统构建。
```

## Technical Requirements

### Dependencies
```bash
# Python (for extract_tweets.py)
# No additional packages required (uses standard library)

# JavaScript (for .js scripts)
# Node.js required
```

### Twitter Data Export
**Required:** Twitter data export in JSON format

**File location:**
```
D:/下载/twitter-2026-01-14-.../data/tweets.js
```

**File format:**
```javascript
window.YTD.tweets.part0 = [
  {
    "tweet": {
      "full_text": "Tweet content",
      "created_at": "Sat Jan 11 08:30:00 +0000 2026",
      "favorite_count": "12",
      "retweet_count": "3"
    }
  },
  ...
];
```

## Usage Examples

### Example 1: Basic Tweet Extraction
```bash
# Extract and view recent tweets
python extract_tweets.py
```

**Output:**
```
总推文数: 1523

=== 最近20条推文 ===

1. Sat Jan 11 08:30:00 +0000 2026
   今天学习了新的AI工具，很有收获！
   ❤️ 12 | 🔁 3
```

### Example 2: Prompt Content Analysis
```bash
# Analyze prompt-related content
node check_prompt_work.js
```

**Output:**
```
=== 检查提示词相关工作 ===

找到 47 条相关推文

=== 主题分析 ===
prompt工程: 12条
提示词拆解: 18条
引用学习: 10条
AI工具: 5条
其他: 2条

=== 高互动提示词推文 ===
1. 互动:45 - 提示词拆解的6个步骤...
2. 互动:38 - 学习大佬的prompt工程方法...
```

### Example 3: Life Game System Analysis
```bash
# Comprehensive personal analysis
node life_game_analysis.js
```

**Output:**
```
=== 生活游戏系统 - Twitter数据分析 ===

=== 第一组：个人特质建模 ===
内容主题分布:
  AI技术: 423条 (27.8%)
  社会评论: 189条 (12.4%)
  互动回复: 356条 (23.4%)

=== 初步特质推断 ===
1. 技术导向型 - 高频讨论AI技术
2. 社会关注型 - 参与社会话题讨论
3. 互动交流型 - 频繁回复他人

=== 第二组：动力源分析 ===
高频词汇:
  "ai": 156次
  "提示词": 89次
  "学习": 78次

=== 第三组：人生目标游戏化 ===
月度活跃度趋势:
  2025-11: 123条
  2025-12: 189条
  2026-01: 234条

=== 第四组：成就系统设计 ===
日常行为统计:
  发推: 1523次
  互动: 812次
  高互动: 234次

=== 第五组：奖励系统 ===
各类型内容平均互动:
  技术分享: 12.4
  观点表达: 8.2
  互动回复: 5.6
  转发分享: 3.4

=== 第六组：防弃坑机制 ===
活跃天数: 234天
平均每日发推: 6.5条
最长连续活跃: 45天
最长间隔: 12天
```

### Example 4: Debug Twitter Data
```bash
# Debug file issues
node debug_tweets.js
```

**Output:**
```
Reading file: D:/下载/twitter-2026-01-14-.../data/tweets.js
File length: 1234567
First 200 chars: window.YTD.tweets.part0 = [...]

Pattern 1: MATCH
Pattern 2: MATCH
Pattern 3: NO MATCH
Pattern 4: MATCH
```

## Analysis Capabilities

### Tweet Extraction Analysis
- **Total tweet count** - How many tweets in total
- **Recent tweets** - Last 20 tweets with engagement metrics
- **Engagement metrics** - Likes and retweets for each tweet

### Prompt Content Analysis
- **Keyword search** - Find tweets containing specific keywords
- **Theme categorization** - Categorize by topic (AI, prompt, learning, etc.)
- **Engagement analysis** - Identify high-engagement content
- **Topic distribution** - Show percentage of each theme

### Life Game System Analysis (6 Groups)

#### Group 1: Personal Trait Modeling
**Goal:** Identify 3-5 stable personality traits

**Analysis:**
- Content theme distribution
- Interaction patterns
- Language style patterns
- Time activity patterns

**Output:** Stable personality traits based on data

#### Group 2: Motivation Source Analysis
**Goal:** Find real motivation sources

**Analysis:**
- High engagement content characteristics
- Repeated themes
- Top keywords

**Output:** Real motivation sources

#### Group 3: Life Goal Gamification
**Goal:** Rewrite long-term goals as main quests

**Analysis:**
- Monthly activity trends
- Long-term focus areas

**Output:** Gamified life goals

#### Group 4: Achievement System Design
**Goal:** Design achievements for daily behaviors

**Analysis:**
- Daily behavior statistics
- Behavior patterns

**Output:** Achievement system design

#### Group 5: Reward System
**Goal:** Design personalized rewards

**Analysis:**
- Engagement by content type
- What content gets high engagement

**Output:** Personalized reward system

#### Group 6: Anti-Abandonment Mechanism
**Goal:** Design failure protection

**Analysis:**
- Activity days
- Average daily tweets
- Longest continuous activity
- Longest gap

**Output:** Failure protection mechanisms

## Common Issues & Solutions

### Q1: File Not Found
**Error:** `ENOENT: no such file or directory`

**Solution:** Ensure Twitter data export exists at the correct path:
```bash
# Check if file exists
ls "D:/下载/twitter-2026-01-14-.../data/tweets.js"
```

### Q2: Regex Pattern Not Matching
**Error:** `SyntaxError: Unexpected token`

**Solution:** Use debug script to test patterns:
```bash
node debug_tweets.js
```

### Q3: JSON Parse Error
**Error:** `SyntaxError: Unexpected token`

**Solution:** Check file format and ensure proper JSON structure

### Q4: No Prompt-Related Content Found
**Error:** `找到 0 条相关推文`

**Solution:** Check if keywords match your content style

## Best Practices

### 1. Data Preparation
- Export Twitter data regularly
- Keep data files organized
- Backup important exports

### 2. Analysis Workflow
1. **Extract tweets** - Get recent data
2. **Debug issues** - Ensure data integrity
3. **Analyze content** - Find patterns
4. **Build systems** - Use insights for personal growth

### 3. Using Analysis Results
- **Personal traits** - Understand your stable characteristics
- **Motivation sources** - Identify what drives you
- **Goal gamification** - Make goals more engaging
- **Achievement system** - Track progress
- **Reward system** - Stay motivated
- **Failure protection** - Prevent abandonment

### 4. Regular Analysis
- Analyze monthly trends
- Track engagement changes
- Update personal systems
- Refine based on new data

## Integration with Other Skills

### Combined Workflow

#### 1. Twitter Analysis + Life Game System
```bash
# Analyze Twitter data
node life_game_analysis.js

# Use insights to build personal systems
# (Integrate with agent-skills for execution)
```

#### 2. Prompt Analysis + Content Creation
```bash
# Find high-engagement prompt content
node check_prompt_work.js

# Use insights for better prompt creation
```

#### 3. Data Debugging + System Building
```bash
# Debug data issues
node debug_tweets.js

# Build systems based on clean data
```

## Script Details

### extract_tweets.py
**Purpose:** Extract and display tweets

**Key Features:**
- Reads tweets.js file
- Extracts JSON data
- Displays recent 20 tweets
- Shows engagement metrics

**File Path:**
```
D:/下载/twitter-2026-01-14-.../data/tweets.js
```

### check_prompt_work.js
**Purpose:** Analyze prompt-related content

**Key Features:**
- Keyword search (8 keywords)
- Theme categorization (5 themes)
- Engagement analysis
- Topic distribution

**Keywords:**
- prompt, 提示词, 拆解, quote, 引用, 分析, 大佬, 学习

**Themes:**
- prompt工程, 提示词拆解, 引用学习, AI工具, 其他

### debug_tweets.js
**Purpose:** Debug Twitter data file

**Key Features:**
- File content inspection
- Multiple regex pattern testing
- Match validation
- Error handling

**Patterns Tested:**
1. `window\.YTD\.tweets\.part0 = (\[.*\]);`
2. `window\.YTD\.tweets\.part0 = (\[.*\])`
3. `part0 = (\[.*\]);`
4. `\[.*\]`

### life_game_analysis.js
**Purpose:** Comprehensive personal analysis (6 groups)

**Key Features:**
- 6 groups of analysis
- Data-driven insights
- Personal system building
- Actionable recommendations

**Analysis Groups:**
1. Personal Trait Modeling
2. Motivation Source Analysis
3. Life Goal Gamification
4. Achievement System Design
5. Reward System
6. Anti-Abandonment Mechanism

## References

- `references/tweet_extraction.md` - Tweet extraction guide
- `references/prompt_analysis.md` - Prompt content analysis
- `references/life_game_system.md` - Life game system methodology

## Version History

### 1.0.0 (2026-01-27)
- Initial documentation
- Complete script descriptions
- Usage examples and best practices
- Integration guidelines
