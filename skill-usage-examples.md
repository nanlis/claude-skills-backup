# 🎯 Claude Skills 使用示例

基于你的Notion文档重构的3个新Skill

---

## 1️⃣ content-creator-x (自媒体内容创作专家)

### 基础使用

```bash
/content-creator-x "帮我创作一条关于AI工具的内容"
```

### 高级使用 (指定细节)

```bash
/content-creator-x "主题: 用AI破解拖延症

要求:
1. 钩子类型: 反常识结论
2. 情绪轨道: 从屈辱感到发现感
3. 内容结构: 钩子(10%) → 痛点(60%) → 洞见(20%) → 互动(10%)
4. 输出: 完整推文内容"
```

### 实际案例

**输入**:
```bash
/content-creator-x "创作账号转型宣言"
```

**输出**:
```
🚨 我的账号要转型了

过去2年，我发了4000+条内容
但大部分都是quote大佬...

2026年，我要做真正的原创：
✅ AI工作流设计师
✅ 拖延症破解者

核心价值:
把复杂的AI工具，变成"说明书式"可执行方案

下周发布:
"AI内容生产系统：每周5小时月入3000"

你准备好一起改变了吗？
```

---

## 2️⃣ prompt-generator-nano (Nano Banana提示词专家)

### 基础使用

```bash
/prompt-generator-nano "生成一张科技感海报的提示词"
```

### 高级使用 (指定细节)

```bash
/prompt-generator-nano "生成科技感海报

要求:
主体: INTJ气质的亚洲男性
环境: 未来感工作室
风格: 赛博朋克+极简主义
用途: X平台封面
分辨率: 1200x675px"
```

### 实际案例

**输入**:
```bash
/prompt-generator-nano "为'AI工作流设计师'主题生成海报提示词"
```

**输出**:
```
任务：生成一张科技感海报，用于X平台封面，风格是赛博朋克+极简主义，构图参考[工作流流程图]。

画面描述：
主体：一位25-30岁亚洲男性，INTJ气质，专注工作状态
动作：双手在键盘上，眼神专注屏幕，表情自信
环境：未来感工作室，背景有AI图标和工作流图表
构图：半身构图，平视略俯，16:9横版
光线：屏幕蓝光为主，环境紫光点缀，科技感光影
风格：赛博朋克+极简主义，未来感氛围

输出要求：
- 生成4张候选图
- 分辨率适合X平台封面
- 画幅比例16:9

负面约束：
- 不要卡通/动漫风格
- 不要过度HDR
- 不要出现多余文字
- 不要肢体畸形
```

**使用方法**:
1. 复制以上提示词到Nano Banana
2. 生成4张候选图
3. 选择最佳的一张

---

## 3️⃣ social-engagement-x (X平台互动专家)

### 基础使用

```bash
/social-engagement-x "为这条推文生成5条评论: [推文内容]"
```

### 高级使用 (指定目标)

```bash
/social-engagement-x "目标推文: AI工具真的能提升效率吗？

要求:
1. 生成5条评论，角度各异
2. 每条15-50字
3. 命中3个以上STEPPS维度
4. 像真实用户，不像AI"
```

### 实际案例

**输入**:
```bash
/social-engagement-x "目标推文: 我用AI写了100篇文章，但粉丝还是不涨，怎么办？"
```

**输出**:
```
1. 我去年也这样，后来发现不是AI的问题，是内容没钩子。加个反常识标题试试？

2. 100篇...太强了！我写了50篇就放弃了。你用的哪个AI工具？求推荐

3. 试试这个公式：极端发现 + 具体数据 + 问题结尾。我用这个涨了500粉

4. 蛙趣，100篇都坚持下来了！这执行力已经超过90%的人了

5. 不是AI的问题，是定位问题。你的粉丝真正想要什么？先想清楚这个
```

---

## 🎯 技能组合使用示例

### 场景1: 完整内容创作流程

```bash
# Step 1: 创意生成
/brainstorming "为@Soranlan设计本周内容创意"

# Step 2: 内容创作
/content-creator-x "主题: 用AI把内容创作效率提升10倍"

# Step 3: 视觉设计
/prompt-generator-nano "生成科技感海报提示词"

# (复制提示词到Nano Banana生成图片)

# Step 4: 发布优化
/x-article-publisher "优化这条推文的发布"

# Step 5: 互动运营
/social-engagement-x "为这条推文生成5条评论"
```

### 场景2: 变现产品设计

```bash
# Step 1: 产品设计
/prompt-generator "设计AI内容生产Prompt模板包"

# Step 2: 视觉设计
/canvas-design "设计产品封面"

# Step 3: 销售文案
/content-creator-x "创作Prompt模板包销售文案"

# Step 4: 质量检查
/verification-before-completion "检查产品质量"
```

### 场景3: 批量互动

```bash
# 并行处理多个目标
/dispatching-parallel-agents "为以下5条热门推文生成评论:
1. [推文1内容]
2. [推文2内容]
3. [推文3内容]
4. [推文4内容]
5. [推文5内容]"
```

---

## 📊 每周执行模板

### 周一: 创意策划

```bash
/brainstorming "为@Soranlan设计本周5个内容创意

要求:
1. 专注AI工作流 + 拖延症破解
2. 每个创意包含: 标题、核心洞察、情绪钩子
3. 考虑2026年AI趋势"
```

### 周二-周三: 内容创作

```bash
/content-creator-x "主题: [今日主题]

详细要求:
1. 钩子类型: [选择一种]
2. 情绪轨道: [选择一种]
3. 内容结构: 钩子(10%) → 痛点(60%) → 洞见(20%) → 互动(10%)
4. 必须有可截图的金句
5. 结尾必须是问题式"
```

### 周四: 发布运营

```bash
# 优化发布
/x-article-publisher "优化这条推文的发布"

# 生成互动评论
/social-engagement-x "为这条推文生成5条评论"
```

### 周五: 数据分析

```bash
/systematic-debugging "分析本周内容表现

数据:
- 粉丝变化: +[数字]
- 内容互动: [数据]
- 变现收入: [金额]

请分析:
1. 表现最好的内容为什么好？
2. 表现最差的内容为什么差？
3. 下周如何优化？"
```

### 周六: 产品优化

```bash
/prompt-generator "优化Prompt模板包

要求:
1. 增加更多实用模板
2. 优化模板说明
3. 添加使用案例"
```

---

## 🎯 不同场景的Skill组合

### 场景A: 日常内容创作 (每周10小时)

```
周一: brainstorming (1小时)
周二: content-creator-x + prompt-generator-nano (3小时)
周三: content-creator-x + prompt-generator-nano (3小时)
周四: x-article-publisher + social-engagement-x (2小时)
周五: systematic-debugging (1小时)
```

### 场景B: 变现产品设计 (每周5小时)

```
周一: prompt-generator (2小时)
周二: canvas-design (1小时)
周三: content-creator-x (1小时)
周四: verification-before-completion (1小时)
```

### 场景C: 社交媒体互动 (每周3小时)

```
每天: social-engagement-x (30分钟)
周末: 深度互动 (1小时)
```

---

## 💡 使用技巧

### 技巧1: 更详细的指令 = 更好的结果

**普通指令**:
```bash
/content-creator-x "创作一条内容"
```

**详细指令**:
```bash
/content-creator-x "主题: 用AI破解拖延症

详细要求:
1. 钩子: 使用'反常识结论'类型
2. 情绪: 从'屈辱感'到'发现感'
3. 结构: 钩子(10%) → 痛点(60%) → 洞见(20%) → 互动(10%)
4. 金句: 必须有一句可截图传播
5. 结尾: 必须是问题式
6. 长度: 不超过280字符"
```

### 技巧2: 使用并行处理提高效率

```bash
/dispatching-parallel-agents "并行执行:
1. 创作2条内容 (content-creator-x)
2. 生成3张视觉 (prompt-generator-nano)
3. 设计Prompt模板 (prompt-generator)"
```

### 技巧3: 使用质量检查确保输出

```bash
/verification-before-completion "检查这条内容的质量

检查清单:
- 钩子是否吸引人？
- 内容是否利他？
- 是否有金句？
- 结尾是否问题式？
- 视觉是否高质量？"
```

---

## 📋 常见问题

### Q1: Skill不生效怎么办？

**解决方案**:
```bash
# 检查Skill是否激活
ls ~/.claude/skills/ | grep content-creator-x

# 如果未激活，重新复制
cp E:/AI/generated-skills/*.md ~/.claude/skills/
```

### Q2: 生成的内容不够好怎么办？

**解决方案**:
```bash
# 提供更详细的指令
/content-creator-x "主题: [主题]

详细要求:
1. 钩子类型: [具体类型]
2. 情绪轨道: [具体轨道]
3. 内容结构: [具体结构]
4. 金句要求: [具体要求]
5. 结尾要求: [具体要求]"
```

### Q3: 如何批量处理？

**解决方案**:
```bash
/dispatching-parallel-agents "并行处理多个任务..."
```

---

## 🎯 30天使用计划

### Week 1: 熟悉Skill
- 每天测试1个Skill
- 理解每个Skill的核心能力
- 建立使用习惯

### Week 2: 组合使用
- 尝试Skill组合
- 建立内容创作流程
- 产出5条高质量内容

### Week 3: 优化效率
- 使用并行处理
- 优化指令质量
- 提升内容表现

### Week 4: 商业化
- 设计变现产品
- 优化销售文案
- 建立收入来源

---

## 💡 关键成功要素

### 1. 指令质量
- 提供详细背景信息
- 明确输出要求
- 指定质量标准

### 2. Skill组合
- 创意 → 内容 → 视觉 → 发布 → 互动 → 分析
- 形成完整工作流

### 3. 持续迭代
- 每周复盘数据
- 优化Skill使用方式
- 建立个人最佳实践

---

## 🚀 立即开始

### 今天测试所有Skill

```bash
# 测试1: 内容创作
/content-creator-x "帮我创作一条关于'用AI破解拖延症'的内容"

# 测试2: 视觉设计
/prompt-generator-nano "生成一张科技感海报的提示词"

# 测试3: 互动评论
/social-engagement-x "为这条推文生成5条评论: AI工具真的能提升效率吗？"
```

### 本周建立工作流

```bash
# 周一: 创意策划
/brainstorming "为@Soranlan设计本周5个内容创意"

# 周二-周三: 内容创作
/content-creator-x "主题: [今日主题]"

# 周四: 发布运营
/x-article-publisher "优化这条推文的发布"

# 周五: 数据分析
/systematic-debugging "分析本周内容表现"
```

---

**记住**: 技能不是越多越好，而是**用得熟练最重要**！

从3个新Skill开始，逐步扩展到完整的Skill系统！ 🎯

---

*生成时间: 2026-01-26*
*Skill数量: 3个新Skill*
*使用指南版本: v1.0*
