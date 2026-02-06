# 你的专属Skill库

基于Notion文档重构的Claude Skills

## Skill列表

### 1. content-creator-x

**描述**: 专精于X平台内容创作，从定位到爆款的完整体系。使用时自动应用自媒体内容创作公理体系

**核心能力**:
- 定位层: 赛道选择 + 差异化定位
- 利他层: 价值设计 + 粉丝需求分析
- 内容层: 钩子设计 + 情绪轨道 + 内容结构
- 传播层: 草船借箭 + 秒回评论 + 大V转帖
- 迭代层: 数据诊断 + 持续优化

**触发词**: 定位, 赛道, 差异化, 个人品牌

**输出格式**: Markdown格式，包含完整的内容框架和可执行步骤

---

### 2. prompt-generator-nano

**描述**: 专精于Nano Banana Pro的提示词生成，五段式结构 + 六轴画面描述

**核心能力**:
- 五段式结构: 任务宣言 + 画面描述 + 参考素材 + 输出要求 + 负面约束
- 六轴画面描述: 主体/动作/环境/构图/光线/风格
- 物理自洽: 材质 + 光学逻辑 + 相机感
- 真实感增强: 皮肤细节 + 毛孔 + 瑕疵

**触发词**: 提示词, nano, banana, 生图

**输出格式**: 完整的Nano Banana提示词，包含五段式结构

---

### 3. social-engagement-x

**描述**: 专精于X平台高质量评论生成，STEPPS模型 + 评论类型配比

**核心能力**:
- STEPPS模型: 社交货币 + 触发器 + 情绪 + 公开性 + 实用价值 + 故事
- 评论类型配比: 5条评论角度各异
- 审查标准: 确保评论质量

**触发词**: 评论, 互动, STEPPS

**输出格式**: 5条评论，每条15-50字，角度各异

---

## 使用方法

### 1. 激活Skill
```bash
# 将Skill文件复制到 ~/.claude/skills/
cp *.md ~/.claude/skills/
```

### 2. 在Claude Code中使用
```bash
# 创作X内容
/content-creator-x 帮我创作一条关于AI工具的内容

# 生成Nano Banana提示词
/prompt-generator-nano 生成一张科技感海报的提示词

# 生成高质量评论
/social-engagement-x 为这条推文生成5条评论
```

### 3. 集成到工作流
```bash
# 使用 dispatching-parallel-agents 并行处理
/dispatching-parallel-agents 同时创作内容和生成视觉
```

## 技能组合建议

### 内容创作流程
1. **创意生成**: brainstorming
2. **内容创作**: content-creator-x
3. **视觉设计**: prompt-generator-nano
4. **互动运营**: social-engagement-x
5. **数据分析**: systematic-debugging

### 变现产品流程
1. **产品设计**: prompt-generator (创建Prompt模板)
2. **课程设计**: writing-plans (制定课程计划)
3. **视觉设计**: canvas-design (设计课程封面)
4. **销售文案**: content-creator-x (创作销售内容)

