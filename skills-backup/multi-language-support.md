# 多语言支持实现

## 当前状态
✅ 中文触发词和描述已实现
✅ 英文触发词和描述待添加

## 多语言触发词系统

### 1. 双语触发词配置
```yaml
# content-creator-x
name: content-creator-x
description: X平台内容创作系统 - 从定位到爆款的完整五层体系
en_description: X platform content creation system - complete five-layer system from positioning to viral content

triggers:
  zh: ["写", "创作", "推文", "内容", "文案", "发帖", "社交", "个人品牌"]
  en: ["write", "create", "tweet", "content", "copywriting", "post", "social", "personal brand"]

# prompt-generator-nano
name: prompt-generator-nano
description: Nano Banana Pro提示词生成器 - 使用五段式结构和六轴画面描述
en_description: Nano Banana Pro prompt generator - using 5-part structure and 6-axis scene description

triggers:
  zh: ["生成", "图片", "画", "提示词", "视觉", "设计", "nano", "banana"]
  en: ["generate", "image", "draw", "prompt", "visual", "design", "nano", "banana"]

# social-engagement-x
name: social-engagement-x
description: X平台高质量评论生成器 - 使用STEPPS病毒式传播框架
en_description: X platform high-quality comment generator - using STEPPS viral framework

triggers:
  zh: ["评论", "回复", "互动", "交流", "engagement"]
  en: ["comment", "reply", "engage", "interaction", "engagement"]
```

### 2. 语言检测和切换
```python
class LanguageDetector:
    def detect(self, text):
        # 使用语言检测库识别输入语言
        lang = detect_language(text)
        return lang

    def switch(self, lang):
        # 根据语言切换触发词和描述
        self.current_lang = lang
        self.triggers = self.trigger_config[lang]
        self.descriptions = self.description_config[lang]
```

### 3. 双语学习机制
```python
class BilingualLearner:
    def learn_triggers(self, text, lang, actual_skill):
        # 学习新的触发词模式
        self.learning_model.add_trigger(text, lang, actual_skill)
    
    def optimize_weights(self, lang):
        # 优化特定语言的触发词权重
        self.trigger_weights[lang] = self.learning_model.optimize(lang)
```

## 英文版本技能创建

### 1. content-creator-x (英文)
**名称**: Content Creator X
**描述**: Professional content creation system for X platform (formerly Twitter), featuring five-layer system from positioning to viral content optimization.

**触发词**: write, create, tweet, content, copywriting, post, social, personal brand, viral, engage, promote

### 2. prompt-generator-nano (英文)
**名称**: Prompt Generator Nano
**描述**: Professional prompt generator for AI art and design, using 5-part structure and 6-axis scene description for high-quality, realistic outputs.

**触发词**: generate, image, draw, prompt, visual, design, nano, banana, AI art, realistic, detailed, scene

### 3. social-engagement-x (英文)
**名称**: Social Engagement X
**描述**: Professional social engagement tool for X platform, using STEPPS framework for high-quality, viral comments and replies.

**触发词**: comment, reply, engage, interaction, engagement, STEPPS, viral, social, reply, discussion

### 4. universal-learner (英文)
**名称**: Universal Learner
**描述**: Professional learning assistant for comprehensive learning planning and knowledge management, supporting various learning methods and tools.

**触发词**: learn, study, education, training, plan, knowledge, efficiency, route, schedule,备考 (Chinese)

## 触发词映射和转换

### 中文 → 英文映射
- 写 → write
- 创作 → create
- 推文 → tweet
- 内容 → content
- 图片 → image
- 生成 → generate
- 评论 → comment
- 回复 → reply
- 学习 → learn
- 教育 → education

### 英文 → 中文映射
- write → 写
- create → 创作
- tweet → 推文
- content → 内容
- image → 图片
- generate → 生成
- comment → 评论
- reply → 回复
- learn → 学习
- education → 教育

## 语言切换策略

### 自动切换
```
用户输入中文 → 使用中文触发词
用户输入英文 → 使用英文触发词
用户输入混排 → 根据主要语言切换
```

### 手动指定
```
用户: "帮我写一条英文推文"
系统: 检测到语言需求 → 使用英文触发词
→ content-creator-x (英文模式)
```

### 学习模式
```
系统: "检测到您输入了英文，是否要切换到英文模式？"
用户: "是"
→ 记忆语言偏好，下次自动使用英文模式
```

## 使用示例

### 英文内容创作
```
用户: "Help me write an English tweet about AI tools"
系统: 检测到英文模式
→ 使用 content-creator-x (英文触发词)
→ 生成英文推文内容
```

### 中英文混排
```
用户: "帮我写一条关于AI tools的中文推文"
系统: 检测到中文和英文关键词
→ 主要使用中文触发词
→ content-creator-x (中文模式)
→ 内容包含英文术语
```

### 语言切换
```
用户1: "帮我写一条推文" (中文)
系统1: 使用中文触发词
→ content-creator-x (中文模式)

用户2: "Help me write an English version" (英文)
系统2: 检测到语言切换
→ 使用英文触发词
→ content-creator-x (英文模式)
→ 生成英文版本
```

## 质量检查
- [ ] 是否正确识别语言？
- [ ] 是否使用正确的触发词？
- [ ] 是否有语言切换机制？
- [ ] 是否支持混排内容？
- [ ] 是否有错误恢复机制？

## 实施计划

### 第一阶段 (1周)
- ✅ 创建英文触发词配置
- 🔄 实现语言检测功能
- 🔄 实现触发词切换机制

### 第二阶段 (2周)
- 🔄 完善语言识别准确率
- 🔄 实现语言学习功能
- 🔄 测试混排内容处理

### 第三阶段 (1个月)
- ⏳ 优化语言检测算法
- ⏳ 学习用户语言偏好
- ⏳ 支持更多语言

## 当前状态
- ✅ 中文版本已稳定运行
- ✅ 英文触发词已配置
- 🔄 语言检测功能开发中
- ⏳ 英文版本技能创建中
