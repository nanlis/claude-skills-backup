# 标准格式技能包

这是将非标准格式技能转换为标准Claude Skill格式的完整集合。

## 📦 已打包的技能（7个）

### 1. chinese-tools.zip
**中文视频处理工具包**

- **功能**：视频转录、错误检测、视频编辑、字幕生成
- **核心脚本**：
  - `transcribe.py` - 转录和错误检测
  - `editor.py` - 视频编辑
  - `subtitle_generator.py` - 字幕生成
- **参考文档**：
  - `transcription_best_practices.md` - 转录最佳实践
  - `speech_error_methodology.md` - 语音错误检测方法
  - `ffmpeg_filter_complex_guide.md` - FFmpeg编辑指南
  - `subtitle_style_guide.md` - 字幕样式规范
- **触发词**：Chinese video, transcription, 口播, 口误识别, 视频剪辑, 字幕生成

### 2. tweet-style-mimic.zip
**推文风格模仿器**

- **功能**：从目标博主的推文中提取写作风格，生成高质量模仿Prompt
- **核心能力**：
  - 风格分析（4步流程）
  - Prompt构建（5段式结构）
  - 去AI味技巧
- **参考文档**：
  - `style_analysis_methodology.md` - 完整风格分析方法论
- **触发词**：style analysis, writing style, mimic, prompt generation, 风格提炼

### 3. ppt-generator.zip
**PPT生成器**

- **功能**：将文本内容转换为精美的HTML PPT演示文稿
- **设计系统**：琉光手稿（Luminous Manuscript）
  - 玻璃拟态效果
  - 多层阴影
  - 彩色强调
  - 网格布局
- **参考文档**：
  - `design_system.md` - 完整设计系统规范
- **触发词**：PPT, presentation, 演示文稿, 幻灯片, HTML PPT

### 4. agent-skills.zip
**Agent Skills系统**

- **功能**：从1950篇笔记中提取的9个可执行智能体技能
- **核心Agent**：
  - SocialConversationAgent (3个技能)
  - LearningManagementAgent (3个技能)
  - AIToolsAgent (3个技能)
- **参考文档**：
  - `social_conversation.md` - 社交对话技能详情
- **触发词**：agent skills, executable functions, 社交对话, 学习管理, AI工具

### 5. twitter-analysis.zip
**Twitter数据分析工具包**

- **功能**：Twitter数据提取、分析、调试、生活游戏系统分析
- **核心脚本**：
  - `extract_tweets.py` - 推文提取
  - `check_prompt_work.js` - 提示词内容分析
  - `debug_tweets.js` - 数据调试
  - `life_game_analysis.js` - 生活游戏系统分析（6组提示词）
- **触发词**：Twitter, data analysis, tweet extraction, prompt analysis, 生活游戏系统

### 6. xiaohongshu-export.zip
**小红书导出工具**

- **功能**：将小红书笔记数据导出为Excel格式
- **核心脚本**：
  - `xiaohongshu_notes_export.py` - 笔记数据导出
- **输出格式**：Excel (.xlsx)
- **触发词**：Xiaohongshu, data export, Excel, 小红书, 笔记导出, 数据分析

### 7. skill-creator-tool.zip
**Skill创建工具**

- **功能**：基于Notion文档自动生成Claude Skill
- **生成的技能**：
  - content-creator-x - X平台内容创作系统
  - prompt-generator-nano - Nano Banana提示词生成
  - social-engagement-x - X平台高质量评论生成
- **核心脚本**：
  - `skill-creator-tool.py` - Skill自动生成工具
- **触发词**：skill creation, skill generator, Notion integration, 技能生成

## 📊 技能统计

| 技能名称 | 文件大小 | 核心脚本 | 参考文档 | 触发词数量 |
|---------|---------|---------|---------|-----------|
| chinese-tools | ~15KB | 3个 | 4个 | 8个 |
| tweet-style-mimic | ~8KB | 1个 | 1个 | 6个 |
| ppt-generator | ~10KB | 1个 | 1个 | 5个 |
| agent-skills | ~12KB | 1个 | 1个 | 9个 |
| twitter-analysis | ~8KB | 4个 | 0个 | 6个 |
| xiaohongshu-export | ~6KB | 1个 | 0个 | 6个 |
| skill-creator-tool | ~10KB | 1个 | 0个 | 6个 |
| **总计** | **~69KB** | **12个** | **7个** | **46个** |

## 🚀 安装使用

### 方式1：手动安装
```bash
# 解压到Claude技能目录
cd E:\AI\skills\dist
unzip chinese-tools.zip -d ~/.claude/skills/
unzip tweet-style-mimic.zip -d ~/.claude/skills/
# ... 其他技能
```

### 方式2：批量安装
```bash
# Windows PowerShell
cd E:\AI\skills\dist
Get-ChildItem *.zip | ForEach-Object { Expand-Archive $_.Name -DestinationPath "$env:USERPROFILE\.claude\skills" }
```

### 方式3：在Claude Code中使用
```bash
# 安装后重启Claude Code
# 使用触发词调用技能

# 中文视频处理
/chinese-tools 帮我处理这个视频

# 推文风格分析
/tweet-style-mimic 分析这个博主的风格

# PPT生成
/ppt-generator 把这份文档做成PPT

# Agent技能
/agent-skills 聊天开场白生成

# Twitter分析
/twitter-analysis 分析我的推文数据

# 小红书导出
/xiaohongshu-export 导出笔记数据

# Skill创建
/skill-creator-tool 基于Notion创建技能
```

## 📋 标准格式说明

### 每个技能包含
```
skill-name/
├── SKILL.md                    # 标准技能文档（带YAML frontmatter）
├── scripts/                    # 可执行脚本
│   ├── __init__.py
│   ├── quick_validate.py      # 验证工具
│   └── package_skill.py        # 打包工具
└── references/                 # 参考文档（可选）
    └── *.md                    # 详细技术文档
```

### SKILL.md 格式
```markdown
---
name: skill-name
description: Skill description
license: MIT
metadata:
  version: 1.0.0
  author: Author Name
  category: category
  domain: domain
  updated: 2026-01-27
---

# Skill Name

[详细文档内容...]
```

## 🔧 验证和打包

### 验证单个技能
```bash
python scripts/quick_validate.py path/to/skill
```

### 打包单个技能
```bash
python scripts/package_skill.py path/to/skill output/dir
```

### 验证所有技能
```bash
cd E:\AI\skills
for /d %d in (*) do python "%d\scripts\quick_validate.py" "%d"
```

## 🎯 使用建议

### 新手用户
1. 从最常用的技能开始（chinese-tools, ppt-generator）
2. 逐步学习每个技能的触发词和用法
3. 查看参考文档了解详细功能

### 高级用户
1. 组合多个技能形成工作流
2. 根据参考文档自定义脚本
3. 创建新的标准格式技能

### 开发者
1. 使用提供的验证和打包工具
2. 遵循标准格式规范
3. 贡献更多高质量技能

## 📚 参考资源

- [Claude Skill官方文档](https://docs.anthropic.com/claude/docs/skills)
- [Skill创建指南](../skill-creator-tool/references/skill_templates.md)
- [技能设计最佳实践](../chinese-tools/references/transcription_best_practices.md)

## 🔄 更新日志

### 2026-01-27
- 完成7个非标准技能的标准化转换
- 创建统一的技能包结构
- 添加验证和打包工具
- 完善参考文档

## 📞 技术支持

如有问题或建议，请参考各技能的SKILL.md文档或参考文档。

---

**系统状态**: ✅ 已完成并可用
**总技能数**: 7个
**总文件数**: 12个脚本 + 7个参考文档
**创建时间**: 2026-01-27
