---
name: skill-creator-tool
description: Automatically generate Claude Skills from Notion documents. Creates content-creator-x, prompt-generator-nano, and social-engagement-x skills with complete workflows and quality checklists. Use when creating new skills or converting existing documentation.
license: MIT
metadata:
  version: 1.0.0
  author: Skill Creator Tool
  category: skill-creation
  domain: skill-generation
  updated: 2026-01-27
  python-tools: skill-creator-tool.py
  skills-generated: 3
---

# Skill Creator Tool

Automatically generate Claude Skills from Notion documents. Creates structured skills with complete workflows and quality checklists.

## Keywords

skill creation, skill generator, Notion integration, content creation, prompt generation, social engagement, Claude Skill, 自动化技能生成, Notion文档转换

## Quick Start

### Generate All Skills
```bash
python skill-creator-tool.py
```

### Generate Specific Skill
```python
from skill_creator_tool import SkillCreator

creator = SkillCreator()
creator.create_content_creator_x()  # X平台内容创作
creator.create_prompt_generator_nano()  # Nano Banana提示词生成
creator.create_social_engagement_x()  # X平台高质量评论
```

## Core Capabilities

### 1. Content Creator X (content-creator-x)

**Purpose:** X platform content creation system with complete workflow from positioning to viral content.

**Structure:**
```
定位层 → 利他层 → 内容层 → 传播层 → 迭代层
```

#### Layer 1: Positioning (定位层)
**Triggers:** 定位, 赛道, 差异化, 个人品牌

**Steps:**
1. Analyze three open-ended questions:
   - Needs that will exist 100 years from now
   - What fans truly want
   - How to win
2. Design differentiation table:
   - Content style
   - Expression method
   - Interaction distance
   - Value delivery
3. Establish personal brand elements:
   - Name/ID
   - Avatar/visual
   - Bio/description

**Output:** Positioning framework and personal brand elements

#### Layer 2: Altruism (利他层)
**Triggers:** 利他, 价值, 粉丝需求

**Steps:**
1. Answer three altruism questions:
   - What do fans want?
   - How to give it?
   - How to exceed expectations?
2. Choose value types:
   - Knowledge value
   - Emotional value
   - Practical value
   - Identity value
3. Check altruism before every post

**Output:** Value design and fan need analysis

#### Layer 3: Content (内容层)
**Triggers:** 内容, 钩子, 情绪, 结构

**Steps:**
1. Choose hook type:
   - Extreme discovery/mistakes
   - Counter-intuitive conclusions
   - Result-first
2. Design emotional track:
   - Humiliation
   - Cost
   - Backlash
   - Absurdity
   - Gentle cruelty
3. Build content structure:
   - Hook (10%)
   - Pain points (60%)
   - Insights (20%)
   - Interaction (10%)

**Output:** Complete content framework

#### Layer 4:传播 (传播层)
**Triggers:** 传播, 草船借箭, 评论, 转帖

**Steps:**
1. Grass boat borrowing arrows:
   - Quote big V
   - High-quality comments
   - Participate in hot topics
2. Reply to comments within 30 minutes
3. Request big V reposts:
   - Explain value to their fans

**Output:**传播 strategy and execution plan

#### Layer 5: Iteration (迭代层)
**Triggers:** 迭代, 数据, 优化, 复盘

**Steps:**
1. 24-hour data diagnosis:
   - Exposure, likes, comments, retweets, favorites
2. Find Top 3 influencing factors:
   - Hook type?
   - Emotional track?
   - Posting time?
3. Adjust only these 3 variables for next batch

**Output:** Data-driven optimization plan

**Quality Checklist:**
- [ ] Used one of three hook types?
- [ ] Focused on 1-2 most painful points?
- [ ] Has quotable golden phrases?
- [ ] Ends with a question?
- [ ] Is it altruistic? What do fans get?

### 2. Prompt Generator Nano (prompt-generator-nano)

**Purpose:** Nano Banana Pro prompt generation with five-segment structure + six-axis scene description.

**Structure:**
```
五段式结构 → 六轴画面描述 → 物理自洽 → 真实感增强
```

#### 1. Five-Segment Structure (五段式结构)
**Triggers:** 提示词, nano, banana, 生图

**Steps:**
1. **Task Statement (任务宣言):** Generation type + usage + style + composition reference
2. **Scene Description (画面描述):** Six-axis complete description
3. **Reference Materials (参考素材):** Image references and consistency requirements
4. **Output Requirements (输出要求):** Generation count + resolution + aspect ratio
5. **Negative Constraints (负面约束):** Avoided errors and issues

**Output:** Complete prompt with all segments

#### 2. Six-Axis Scene Description (六轴画面描述)
**Triggers:** 六轴, 画面, 描述

**Steps:**
1. **Subject (主体):** Age/gender/appearance/temperament, skin texture, bone structure
2. **Action (动作):** What doing? Expression? Interaction object?
3. **Environment (环境):** Indoor/outdoor? Key background elements?
4. **Composition (构图):** Shot type/camera angle/aspect ratio
5. **Lighting (光线):** Key light/fill light/color temperature/time
6. **Style (风格):** Real photo/illustration? Atmosphere?

**Output:** Complete six-axis description

#### 3. Physical Self-Consistency (物理自洽)
**Triggers:** 物理, 材质, 光学, 相机

**Steps:**
1. **Material (材质):** Skin moisture, hair wetness, stone texture, tile seams
2. **Optical Logic (光学逻辑):** Key + fill + color temperature, reject HDR
3. **Camera Feel (相机感):** Focal length/aperture/depth of field/noise

**Output:** Physically consistent scene description

#### 4. Realism Enhancement (真实感增强)
**Triggers:** 真实感, 皮肤, 毛孔, 瑕疵

**Steps:**
1. **Skin Details (皮肤细节):** Visible pores, fine lines and wrinkles
2. **Natural Flaws (自然瑕疵):** Fine peach fuzz, natural imperfections
3. **Dryness (干燥感):** Slight dryness on lips and nose

**Output:** Enhanced realism details

**Quality Checklist:**
- [ ] Uses natural language to describe scenes?
- [ ] Six axes complete?
- [ ] Has negative constraints?
- [ ] Avoids keyword stacking?

### 3. Social Engagement X (social-engagement-x)

**Purpose:** X platform high-quality comment generation with STEPPS model + comment type ratio.

**Structure:**
```
STEPPS模型 → 评论类型配比 → 审查标准
```

#### 1. STEPPS Model (STEPPS模型)
**Triggers:** 评论, 互动, STEPPS

**Steps:**
1. **Social Currency (社交货币):** Make sharers appear smart/tasteful/informed
2. **Triggers (触发器):** Bind to high-frequency scenarios, easy to remember
3. **Emotion (情绪):** High-arousal emotions (anger/excitement/awe/humor)
4. **Publicity (公开性):** Easily visible/imitated behaviors
5. **Practical Value (实用价值):** Direct help to others
6. **Stories (故事):** Specific cases/personal experiences

**Output:** Comments that trigger sharing

#### 2. Comment Type Ratio (评论类型配比)
**Triggers:** 评论类型, 配比

**Steps:**
1. **接梗款 (1条):** Humorous response to original post, quickly build closeness
2. **经验款 (1-2条):** Share similar experiences, social currency + story
3. **实用款 (1条):** Give specific tips/information
4. **争议款 (0-1条):** Raise different views, trigger discussion
5. **互动款 (0-1条):** Ask questions/seek help, guide replies

**Output:** 5 comments with different angles

#### 3. Review Standards (审查标准)
**Triggers:** 审查, 质量

**Steps:**
1. **Like Real User? (像真实用户吗?):** Not like marketing/AI
2. **STEPPS Dimensions (STEPPS命中几个维度?):** How many dimensions hit?
3. **Appropriate Length (长度合适吗?):** 15-50 characters
4. **High Emotional Arousal (情绪唤醒度高吗?):** Strong emotions
5. **Interaction/Share Motivation (有互动/转发动力吗?):** Drive engagement

**Output:** Quality-assured comments

**Quality Checklist:**
- [ ] Like real user?
- [ ] Hit 2+ STEPPS dimensions?
- [ ] Appropriate length?
- [ ] High emotional arousal?

## Technical Requirements

### Dependencies
```bash
# Python standard library only
# No external packages required
```

### File Structure
```
E:\AI\skills\skill-creator-tool\
├── SKILL.md
├── scripts/
│   ├── __init__.py
│   ├── quick_validate.py
│   └── skill-creator-tool.py
└── references/
    └── skill_templates.md
```

## Usage Examples

### Example 1: Generate All Skills
```bash
python skill-creator-tool.py
```

**Output:**
```
[START] Creating Skills...
[OK] Created: E:/AI/generated-skills/content-creator-x.md
[OK] Created: E:/AI/generated-skills/prompt-generator-nano.md
[OK] Created: E:/AI/generated-skills/social-engagement-x.md
[OK] Index created: E:/AI/generated-skills/README.md

[DONE] Created 3 Skills
[PATH] Saved to: E:/AI/generated-skills
```

### Example 2: Generate Specific Skill
```python
from skill_creator_tool import SkillCreator

creator = SkillCreator(base_path="E:/资源库/notion documents/私人与共享")

# Generate content creator skill
skill = creator.create_content_creator_x()
print(f"Created: {skill['name']}")
print(f"Description: {skill['description']}")
```

### Example 3: Use Generated Skills
```bash
# After generating skills, copy to Claude skills directory
cp E:/AI/generated-skills/*.md ~/.claude/skills/

# In Claude Code, use the skills
/content-creator-x 帮我创作一条关于AI工具的内容

/prompt-generator-nano 生成一张科技感海报的提示词

/social-engagement-x 为这条推文生成5条评论
```

## Generated Skills Details

### Content Creator X

**Output Format:** Markdown with complete content framework and executable steps

**Skill Layers:**
1. **定位层** - Positioning + differentiation
2. **利他层** - Value design + fan needs
3. **内容层** - Hook design + emotional track + structure
4. **传播层** - Grass boat arrows + comment reply + big V repost
5. **迭代层** - Data diagnosis + continuous optimization

**Use Cases:**
- X platform content creation
- Social media strategy
- Personal brand building
- Content optimization

### Prompt Generator Nano

**Output Format:** Complete Nano Banana prompt with five-segment structure

**Skill Components:**
1. **五段式结构** - Task + scene + reference + output + constraints
2. **六轴画面描述** - Subject/action/environment/composition/lighting/style
3. **物理自洽** - Material + optical logic + camera feel
4. **真实感增强** - Skin details + pores + flaws

**Use Cases:**
- AI image generation
- Nano Banana Pro prompts
- Visual content creation
- Design workflows

### Social Engagement X

**Output Format:** 5 comments, 15-50 characters each, different angles

**Skill Components:**
1. **STEPPS模型** - Social currency + triggers + emotion + publicity + value + stories
2. **评论类型配比** -接梗/经验/实用/争议/互动 (5 types)
3. **审查标准** - Quality assurance checklist

**Use Cases:**
- X platform engagement
- Comment generation
- Community building
- Social interaction

## Integration with Other Skills

### Combined Workflow

#### 1. Content Creation Pipeline
```bash
# 1. Generate content framework
/content-creator-x 帮我创作一条关于AI工具的内容

# 2. Generate visual assets
/prompt-generator-nano 生成科技感海报的提示词

# 3. Generate engagement comments
/social-engagement-x 为这条推文生成5条评论
```

#### 2. Product Development
```bash
# 1. Design product (using skill-creator-tool)
python skill-creator-tool.py

# 2. Create course (using writing-plans)
/writing-plans 制定课程计划

# 3. Design visuals (using prompt-generator-nano)
/prompt-generator-nano 生成课程封面的提示词

# 4. Create sales content (using content-creator-x)
/content-creator-x 创作销售文案
```

#### 3. Parallel Processing
```bash
# Use dispatching-parallel-agents for parallel execution
/dispatching-parallel-agents 同时创作内容和生成视觉
```

## Skill Templates

### Template 1: Content Creation Skill
```markdown
# Skill Name

## Core Capabilities

### 1. Layer Name
**Triggers:** 关键词1, 关键词2, 关键词3

**Steps:**
1. Step 1 description
2. Step 2 description
3. Step 3 description

**Output:** Output description

### 2. Layer Name
...

## Quality Checklist
- [ ] Checklist item 1
- [ ] Checklist item 2
```

### Template 2: Prompt Generation Skill
```markdown
# Skill Name

## Core Capabilities

### 1. Structure Name
**Triggers:** 关键词1, 关键词2

**Steps:**
1. Component 1: Description
2. Component 2: Description
3. Component 3: Description

**Output:** Complete prompt structure

## Quality Checklist
- [ ] Checklist item 1
- [ ] Checklist item 2
```

### Template 3: Engagement Skill
```markdown
# Skill Name

## Core Capabilities

### 1. Model Name
**Triggers:** 关键词1, 关键词2

**Steps:**
1. Dimension 1: Description
2. Dimension 2: Description
3. Dimension 3: Description

**Output:** Engagement content

### 2. Type Ratio
**Steps:**
1. Type 1 (count): Description
2. Type 2 (count): Description
3. Type 3 (count): Description

**Output:** Multiple content pieces

## Quality Checklist
- [ ] Checklist item 1
- [ ] Checklist item 2
```

## Best Practices

### 1. Skill Design
- **Clear triggers** - Easy to remember and use
- **Structured steps** - Logical flow
- **Specific output** - Clear deliverables
- **Quality checks** - Ensure consistency

### 2. Documentation
- **Complete examples** - Show real usage
- **Quality criteria** - Define success metrics
- **Integration points** - Show how to combine skills
- **Troubleshooting** - Common issues and solutions

### 3. Skill Generation
- **Consistent format** - Use templates
- **Clear naming** - Descriptive skill names
- **Comprehensive coverage** - All necessary components
- **Quality assurance** - Checklists and validation

### 4. Usage
- **Start simple** - Use one skill at a time
- **Combine strategically** - Build workflows
- **Iterate based on data** - Use feedback to improve
- **Share and collaborate** - Use with team

## Common Use Cases

### Use Case 1: Personal Brand Building
```bash
# 1. Define positioning
/content-creator-x 帮我定位个人品牌

# 2. Create content
/content-creator-x 创作本周内容

# 3. Generate visuals
/prompt-generator-nano 生成品牌视觉

# 4. Engage audience
/social-engagement-x 为热门话题生成评论
```

### Use Case 2: Product Launch
```bash
# 1. Create launch content
/content-creator-x 创作产品发布内容

# 2. Generate product visuals
/prompt-generator-nano 生成产品展示图

# 3. Engage community
/social-engagement-x 为产品讨论生成评论

# 4. Iterate based on data
/verification-before-completion 检查内容质量
```

### Use Case 3: Content Agency
```bash
# 1. Client positioning
/content-creator-x 为客户定位内容策略

# 2. Content production
/content-creator-x 创作客户内容

# 3. Visual production
/prompt-generator-nano 生成客户视觉

# 4. Engagement management
/social-engagement-x 管理客户互动
```

## Troubleshooting

### Q1: Skill Generation Failed
**Error:** File not found or permission denied

**Solution:** Check base path and output directory:
```python
creator = SkillCreator(base_path="E:/资源库/notion documents/私人与共享")
```

### Q2: Notion Documents Not Found
**Error:** No documents to process

**Solution:** Ensure Notion documents exist at specified path:
```bash
ls "E:/资源库/notion documents/私人与共享"
```

### Q3: Encoding Issues
**Error:** UnicodeDecodeError

**Solution:** Ensure UTF-8 encoding:
```python
with open(file, 'r', encoding='utf-8') as f:
    content = f.read()
```

### Q4: Skill Not Working in Claude
**Error:** Skill not recognized

**Solution:** Copy to correct directory:
```bash
cp E:/AI/generated-skills/*.md ~/.claude/skills/
```

## Advanced Usage

### 1. Custom Skill Generation
```python
from skill_creator_tool import SkillCreator

creator = SkillCreator()

# Generate specific skill
skill = creator.create_content_creator_x()

# Customize skill
skill['name'] = 'my-custom-skill'
skill['description'] = 'My custom skill description'

# Save custom skill
import json
with open('custom_skill.json', 'w', encoding='utf-8') as f:
    json.dump(skill, f, ensure_ascii=False, indent=2)
```

### 2. Batch Generation
```python
from skill_creator_tool import SkillCreator

creator = SkillCreator()

# Generate multiple skills
skills = [
    creator.create_content_creator_x(),
    creator.create_prompt_generator_nano(),
    creator.create_social_engagement_x()
]

# Create skill index
creator.create_skill_index(skills)
```

### 3. Integration with Other Tools
```python
from skill_creator_tool import SkillCreator
from agent_skills import AgentRegistry

# Generate skills
creator = SkillCreator()
creator.create_all_skills()

# Use generated skills with agent
registry = AgentRegistry()
result = registry.execute_skill("知识转化", {
    "raw_content": "Generated skill documentation...",
    "target_format": "口语化"
})
```

## References

- `references/skill_templates.md` - Skill design templates
- `references/notion_integration.md` - Notion document processing
- `references/quality_checklists.md` - Quality assurance checklists

## Version History

### 1.0.0 (2026-01-27)
- Initial documentation
- Complete skill generation functionality
- Three core skills (content-creator-x, prompt-generator-nano, social-engagement-x)
- Quality checklists and templates
