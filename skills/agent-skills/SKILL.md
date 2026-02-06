---
name: agent-skills
description: Executable agent skills extracted from 1950 notes. Includes social conversation, learning management, and AI tools skills. Provides 9 executable Python functions for chat, study planning, prompt optimization, and more. Use when needing callable skills rather than prompt templates.
license: MIT
metadata:
  version: 1.0.0
  author: Agent Skills System
  category: agent-skills
  domain: executable-skills
  updated: 2026-01-27
  python-tools: agent_registry.py, social_agent.py, learning_agent.py, ai_tools_agent.py
  skills-count: 9
---

# Agent Skills System

Executable agent skills extracted from 1950 notes. Provides 9 callable Python functions for social conversation, learning management, and AI tools.

## Keywords

agent skills, executable functions, social conversation, learning management, AI tools, prompt optimization, chat skills, study planning, knowledge transformation, callable skills

## Quick Start

### Basic Usage
```python
from agent_skills import AgentRegistry

registry = AgentRegistry()

# Execute any skill
result = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["美食", "旅行"]}
})

print(result["data"]["opening_examples"][0])
```

### Interactive Runner
```python
from agent_skills import AgentRunner

runner = AgentRunner()

# Auto-match skill
result = runner.chat("帮我生成开场白")
print(result["data"]["opening_examples"])
```

### Batch Execution
```python
runner = AgentRunner(registry)

tasks = [
    {"agent": "社交对话Agent", "method": "generate_opening_message", "params": {...}},
    {"agent": "学习管理Agent", "method": "generate_study_plan", "params": {...}}
]

results = runner.batch_execute(tasks)
```

## Core Capabilities

### 1. Social Conversation Agent (社交对话Agent)

#### Skill 1: Chat Opening Generator (聊天开场白生成器)
**Purpose:** Generate customized opening messages for social conversations

**Input Parameters:**
- `context_type`: "陌生" | "朋友" | "暧昧"
- `relationship_stage`: "刚加微信" | "聊过几次" | "有互动"
- `girl_profile`: {"朋友圈特征": ["自拍", "美食", "旅行", "无朋友圈"]}

**Output:**
```json
{
  "success": true,
  "data": {
    "strategy_type": "表情包/撩人开场",
    "opening_examples": ["发一个可爱的表情包，然后说：'发现你的朋友圈很有有意思'"],
    "profile_tips": ["可以夸赞审美/气质，避免直接说漂亮"],
    "recommended_topics": ["探店经历", "旅行话题"],
    "warning": "避免查户口式提问，保持轻松自然"
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["美食", "旅行"]}
})

# Output:
# {
#   "strategy_type": "表情包/撩人开场",
#   "opening_examples": ["发一个可爱的表情包..."],
#   "recommended_topics": ["探店经历", "旅行话题"],
#   "warning": "避免查户口式提问"
# }
```

#### Skill 2: Chat State Diagnosis (聊天状态诊断器)
**Purpose:** Analyze chat state and provide action strategies

**Input Parameters:**
- `response_text`: 女生回复内容
- `response_time`: 回复时间(秒)
- `emoji_usage`: 表情使用频率(0-1)

**Output:**
```json
{
  "data": {
    "state": "热情回复",
    "strategy": "快速升温/邀约测试",
    "risk_level": "低",
    "confidence_score": 0.8,
    "action_plan": ["1. 快速推进话题", "2. 测试邀约意愿", ...]
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("聊天状态诊断", {
    "response_text": "哈哈，挺有意思的",
    "response_time": 120,
    "emoji_usage": 0.3
})

# Output:
# {
#   "state": "热情回复",
#   "strategy": "快速升温/邀约测试",
#   "risk_level": "低",
#   "confidence_score": 0.8,
#   "action_plan": [...]
# }
```

#### Skill 3: Value Display Script (价值展示话术生成器)
**Purpose:** Transform ordinary activities into high-value expressions

**Input Parameters:**
- `current_activity`: 当前活动
- `target_value_type`: "事业心" | "生活品味" | "爱心" | "有趣"

**Output:**
```json
{
  "data": {
    "original": "吃炒粉",
    "transformed": "在品尝地道美食，朋友推荐的排队名店",
    "value_type": "生活品味"
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("价值展示话术", {
    "current_activity": "吃炒粉",
    "target_value_type": "生活品味"
})

# Output:
# {
#   "original": "吃炒粉",
#   "transformed": "在品尝地道美食，朋友推荐的排队名店",
#   "value_type": "生活品味"
# }
```

### 2. Learning Management Agent (学习管理Agent)

#### Skill 4: Knowledge Transformation (知识转化工作流)
**Purpose:** Transform complex content into accessible formats

**Input Parameters:**
- `raw_content`: 原始复杂内容
- `target_format`: "口语化" | "故事化" | "框架化" | "比喻化"

**Output:**
```json
{
  "data": {
    "original": "法律行为是人们在意志控制下实施的受法律调整并产生法律上的后果的行为",
    "transformed": "法律行为是人自愿做的、受法律管的事",
    "summary": "法律行为是行为",
    "complexity_reduction": 0.12
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("知识转化", {
    "raw_content": "法律行为是人们在意志控制下实施的受法律调整并产生法律上的后果的行为",
    "target_format": "口语化"
})

# Output:
# {
#   "original": "法律行为是人们...",
#   "transformed": "法律行为是人自愿做的...",
#   "summary": "法律行为是行为",
#   "complexity_reduction": 0.12
# }
```

#### Skill 5: Study Plan Generator (学习计划生成器)
**Purpose:** Generate optimized study schedules

**Input Parameters:**
- `total_content`: 内容描述或章节列表
- `available_time`: 每日可用时间(分钟)
- `deadline`: 截止日期

**Output:**
```json
{
  "data": {
    "total_chapters": 2,
    "days_available": 10,
    "daily_chapters": 1,
    "schedule": [...],
    "study_tips": ["使用间隔重复法", ...]
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("学习计划生成", {
    "total_content": "第一章 基础\n第二章 进阶",
    "available_time": 60,
    "deadline": "2026-01-25"
})

# Output:
# {
#   "total_chapters": 2,
#   "days_available": 10,
#   "daily_chapters": 1,
#   "schedule": [...],
#   "study_tips": ["使用间隔重复法", ...]
# }
```

#### Skill 6: Concept Parser (概念解析器)
**Purpose:** Break down complex concepts into digestible parts

**Input Parameters:**
- `concept_text`: 复杂概念文本

**Output:**
```json
{
  "data": {
    "main_structure": "法律行为是...",
    "features": ["特征1", "特征2", "特征3"],
    "simplified": "行为是人自愿做的...",
    "mnemonic": "记忆口诀: ..."
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("概念解析", {
    "concept_text": "法律行为是人们在意志控制下实施的受法律调整并产生法律上的后果的行为"
})

# Output:
# {
#   "main_structure": "法律行为是...",
#   "features": [...],
#   "simplified": "行为是人自愿做的...",
#   "mnemonic": "记忆口诀: ..."
# }
```

### 3. AI Tools Agent (AI工具Agent)

#### Skill 7: Prompt Optimizer (Prompt优化器)
**Purpose:** Remove AI patterns and make prompts more natural

**Input Parameters:**
- `prompt`: 原始Prompt
- `target_style`: "自然" | "专业" | "简洁" | "详细"

**Output:**
```json
{
  "data": {
    "original": "基于以上分析，总而言之，这个方案具有重要意义",
    "optimized": "这样看来，这个方案很重要",
    "improvements": ["替换了AI词汇: 总而言之", ...],
    "ai_word_removed": 4
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("Prompt优化", {
    "prompt": "基于以上分析，总而言之，这个方案具有重要意义",
    "target_style": "自然"
})

# Output:
# {
#   "original": "基于以上分析，总而言之...",
#   "optimized": "这样看来，这个方案很重要",
#   "improvements": ["替换了AI词汇: 总而言之", ...],
#   "ai_word_removed": 4
# }
```

#### Skill 8: Copywriting Style Transfer (文案风格转换器)
**Purpose:** Transform AI-generated copy into natural human language

**Input Parameters:**
- `original_text`: AI生成的文案
- `target_style`: "自然" | "细腻" | "俏皮" | "温柔"
- `tone_params`: {"温度": 0.8, "长度": "中", "边界感": "适中"}

**Output:**
```json
{
  "data": {
    "original": "总而言之，这个产品能够赋能用户",
    "transformed": "我觉得，这个产品真的能帮到你😊",
    "ai_patterns_removed": ["总而言之", "赋能"]
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("文案风格转换", {
    "original_text": "总而言之，这个产品能够赋能用户",
    "target_style": "自然",
    "tone_params": {"温度": 0.8, "长度": "中", "边界感": "适中"}
})

# Output:
# {
#   "original": "总而言之，这个产品能够赋能用户",
#   "transformed": "我觉得，这个产品真的能帮到你😊",
#   "ai_patterns_removed": ["总而言之", "赋能"]
# }
```

#### Skill 9: Book Analysis Prompt Generator (书籍分析Prompt生成器)
**Purpose:** Generate structured analysis prompts for book reading

**Input Parameters:**
- `book_title`: 书名
- `domain`: 领域
- `analysis_types`: 分析类型列表

**Output:**
```json
{
  "data": {
    "book": "思考，快与慢",
    "domain": "行为经济学",
    "prompts": {
      "独特性定位": "# 独特性与坐标系定位\n请分析...",
      "核心假设挑战": "# 核心假设挑战\n请挑战..."
    }
  }
}
```

**Usage Example:**
```python
result = registry.execute_skill("书籍分析Prompt生成", {
    "book_title": "思考，快与慢",
    "domain": "行为经济学",
    "analysis_types": ["独特性定位", "核心假设挑战", "盲点侦测"]
})

# Output:
# {
#   "book": "思考，快与慢",
#   "domain": "行为经济学",
#   "prompts": {
#     "独特性定位": "# 独特性与坐标系定位\n请分析...",
#     "核心假设挑战": "# 核心假设挑战\n请挑战..."
#   }
# }
```

## Technical Requirements

### Dependencies
```bash
pip install  # No external dependencies required (pure Python)
```

### Directory Structure
```
agent_skills/
├── __init__.py              # Module entry point
├── agent_registry.py        # Registry + executor
├── social_agent.py          # Social conversation agent
├── learning_agent.py        # Learning management agent
├── ai_tools_agent.py        # AI tools agent
└── README.md                # Documentation
```

### Class Design

#### AgentRegistry
```python
def load_agents()           # Auto-load all agents
def execute_skill(name, params)  # Execute specific skill
def execute(agent, method, params)  # Specify agent and method
def search_skills(query)    # Search skills
def list_skills()           # List all skills
```

#### AgentRunner
```python
def chat(input, context)    # Interactive call
def batch_execute(tasks)    # Batch execution
```

## Usage Examples

### Example 1: Social Chat Preparation
```python
# Prepare to chat with a new contact
registry = AgentRegistry()

# 1. Generate opening message
opening = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["美食", "旅行"]}
})

print("开场白:", opening["data"]["opening_examples"][0])
print("话题:", opening["data"]["recommended_topics"])

# 2. Diagnose state if she replies
diagnosis = registry.execute_skill("聊天状态诊断", {
    "response_text": "哈哈，好啊",
    "response_time": 60,
    "emoji_usage": 0.4
})

print("状态:", diagnosis["data"]["state"])
print("策略:", diagnosis["data"]["strategy"])
```

### Example 2: Learning New Knowledge
```python
# Learn complex concepts
registry = AgentRegistry()

# 1. Parse concept
parsed = registry.execute_skill("概念解析", {
    "concept_text": "复杂法律概念..."
})

# 2. Transform to accessible format
transformed = registry.execute_skill("知识转化", {
    "raw_content": parsed["data"]["simplified"],
    "target_format": "口语化"
})

# 3. Generate study plan
plan = registry.execute_skill("学习计划生成", {
    "total_content": "学习内容...",
    "available_time": 45,
    "deadline": "2026-01-25"
})

print("简化:", transformed["data"]["transformed"])
print("计划:", plan["data"]["schedule"])
```

### Example 3: AI Tool Optimization
```python
# Optimize AI-generated prompts
registry = AgentRegistry()

# 1. Optimize prompt
optimized = registry.execute_skill("Prompt优化", {
    "prompt": "AI生成的冗长Prompt...",
    "target_style": "自然"
})

# 2. Transform copy style
文案 = registry.execute_skill("文案风格转换", {
    "original_text": optimized["data"]["optimized"],
    "target_style": "细腻",
    "tone_params": {"温度": 0.9}
})

print("优化后:", 文案["data"]["transformed"])
```

## Skill Statistics

| Category | Agent | Skills Count | Use Cases |
|----------|-------|--------------|-----------|
| Social Conversation | SocialConversationAgent | 3 | Chat opening, state diagnosis, value display |
| Learning Management | LearningManagementAgent | 3 | Knowledge transformation, plan generation, concept parsing |
| AI Tools | AIToolsAgent | 3 | Prompt optimization, style transfer, book analysis |
| **Total** | **3 Agents** | **9 Skills** | **Daily + Learning + AI Applications** |

## Skill-Note Mapping

| Skill | Source Note | Note Content |
|-------|-------------|--------------|
| 聊天开场白生成 | talk/20251031_第四天 聊天技巧 | WeChat chat opening classification strategy |
| 聊天状态诊断 | talk/20251029_实战案例 | Chat state recognition and response |
| 价值展示话术 | talk/20251027_恋爱概率学 | High-value expression techniques |
| 知识转化 | 法学/20230302_长难句方法 | Complex knowledge simplification |
| 学习计划生成 | 认知拼图/20230316_学习方法 | Efficient learning time planning |
| 概念解析 | 法学/20230302_长难句方法 | Legal concept parsing framework |
| Prompt优化 | 认知拼图/20250820_ChatGPT文案助手 | AI copy de-templating |
| 文案风格转换 | 认知拼图/20250820_ChatGPT文案助手 | Natural expression techniques |
| 书籍分析Prompt | 未分类/20260111_书籍分析方法 | Deep reading analysis framework |

## Key Differences from Prompt Templates

### ❌ Prompt Framework (Old)
```python
# Only generates prompt templates
result = skill_framework.execute(params)
# Output: "Please write article according to format: ..."
# Requires manual copy-paste to AI chat
```

### ✅ Agent Skills (New)
```python
# Directly executes computable logic
result = registry.execute_skill("聊天状态诊断", {
    "response_text": "哈哈",
    "response_time": 60
})
# Output: {"state": "热情回复", "strategy": "...", "action_plan": [...]}
# Can be directly used for Agent decisions
```

**Core Differences:**
- **Prompt Templates**: Generate text, requires manual operation
- **Agent Skills**: Execute functions, return structured data, programmatically callable

## Best Practices

### 1. Skill Selection
- **Social scenarios**: Use SocialConversationAgent
- **Learning scenarios**: Use LearningManagementAgent
- **AI optimization**: Use AIToolsAgent

### 2. Parameter Validation
Always provide required parameters:
```python
# Check required parameters
result = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",  # Required
    "relationship_stage": "刚加微信",  # Required
    "girl_profile": {"朋友圈特征": ["美食"]}  # Required
})
```

### 3. Error Handling
```python
try:
    result = registry.execute_skill(skill_name, params)
    if result.get("success"):
        print(result["data"])
    else:
        print("Error:", result.get("error"))
except Exception as e:
    print(f"Execution failed: {e}")
```

### 4. Batch Processing
```python
# Execute multiple skills
tasks = [
    {"skill": "聊天开场白生成", "params": {...}},
    {"skill": "学习计划生成", "params": {...}}
]

results = []
for task in tasks:
    result = registry.execute_skill(task["skill"], task["params"])
    results.append(result)
```

## Extension Guide

### Adding New Skills

#### Step 1: Create Agent File
```python
# agent_skills/my_agent.py

class MyAgent:
    def __init__(self):
        self.metadata = {
            "name": "我的Agent",
            "skills": ["我的技能"],
            "category": "分类",
            "version": "1.0"
        }

    def my_skill(self, param1: str, param2: int) -> Dict[str, Any]:
        """
        技能描述

        输入:
        - param1: 参数1说明
        - param2: 参数2说明

        输出: 结果说明
        """
        # Implementation logic
        return {
            "success": True,
            "data": {
                "result": "计算结果"
            }
        }
```

#### Step 2: Auto-Loading
No manual registration needed. System automatically scans `*_agent.py` files.

#### Step 3: Usage
```python
registry = AgentRegistry()
result = registry.execute_skill("我的技能", {"param1": "test", "param2": 42})
```

## Troubleshooting

### Q1: Skill Not Found
**Cause:** Skill name mismatch

**Solution:**
```python
# List all available skills
registry = AgentRegistry()
print(registry.list_skills())
```

### Q2: Parameter Error
**Cause:** Missing required parameters

**Solution:** Check each skill's documentation for required parameters

### Q3: Agent Loading Failed
**Cause:** File format error

**Solution:** Ensure Agent class ends with `Agent` and has `metadata` attribute

## References

- `references/social_conversation.md` - Social conversation skill details
- `references/learning_management.md` - Learning management skill details
- `references/ai_tools.md` - AI tools skill details

## License

MIT License
