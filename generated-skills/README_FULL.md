# Generated Skills - Full Documentation

**Version**: 1.0.0
**Last Updated**: 2026-01-26
**License**: MIT

---

## 📋 Overview

This package contains 3 specialized Claude skills for social media content creation and engagement on X (formerly Twitter).

### Skills Included

| Skill | Category | Description | Use Case |
|-------|----------|-------------|----------|
| **content-creator-x** | Content Creation | 5-layer framework for viral X content | Creating posts, threads, content strategy |
| **prompt-generator-nano** | AI Art / Prompt Engineering | Structured prompts for Nano Banana Pro | Generating AI images, visual content |
| **social-engagement-x** | Social Media / Engagement | STEPPS-based comment generation | Building engagement, community interaction |

---

## 🎯 Skill Details

### 1. content-creator-x

**Purpose**: Comprehensive X content creation from positioning to viral optimization.

**Core Framework (5 Layers)**:
1. **定位层** - Track selection + Differentiated positioning
2. **利他层** - Value design + Fan demand analysis
3. **内容层** - Hook design + Emotional track + Content structure
4. **传播层** - Grass boat arrows + Comment reply + Big V repost
5. **迭代层** - Data diagnosis + Continuous optimization

**Triggers**: 定位, 赛道, 差异化, 个人品牌, 内容, 钩子, 情绪, 结构, 传播, 迭代, 数据, 优化

**Example Usage**:
```bash
/content-creator-x 帮我创作一条关于AI工具的内容
/content-creator-x 我想做AI编程教学，帮我设计差异化定位
/content-creator-x 分析这条推文的数据，给出优化建议
```

**Output**: Markdown format with 5-layer strategy and actionable steps

---

### 2. prompt-generator-nano

**Purpose**: Professional-grade prompts for Nano Banana Pro AI image generation.

**Core Framework**:
1. **五段式结构** - Task + Visual + References + Requirements + Constraints
2. **六轴画面描述** - Subject/Action/Environment/Composition/Light/Style
3. **物理自洽** - Material + Optical logic + Camera feel
4. **真实感增强** - Skin details + Pores + Imperfections

**Triggers**: 提示词, nano, banana, 生图, 六轴, 画面, 描述, 物理, 材质, 光学, 相机, 真实感, 皮肤, 毛孔, 瑕疵

**Example Usage**:
```bash
/prompt-generator-nano 生成一张科技感海报的提示词
/prompt-generator-nano 生成一张室内设计师在工作台前的写实照片
/prompt-generator-nano 生成一张智能手表的产品摄影，白色背景
```

**Output**: Complete Nano Banana prompt with 5-part structure

---

### 3. social-engagement-x

**Purpose**: High-quality, viral comment generation using STEPPS framework.

**Core Framework**:
1. **STEPPS模型** - Social Currency + Triggers + Emotion + Publicity + Practical Value + Stories
2. **评论类型配比** - 5 comments with different angles (接梗款/经验款/实用款/争议款/互动款)
3. **审查标准** - Quality review for authenticity and engagement

**Triggers**: 评论, 互动, STEPPS, 评论类型, 配比, 审查, 质量

**Example Usage**:
```bash
/social-engagement-x 为这条推文生成5条评论
/social-engagement-x 为这条关于AI工具的推文生成幽默风格的评论
/social-engagement-x 为这条技术讨论生成专业但友好的评论
```

**Output**: 5 comments (15-50 characters each) with quality review checklist

---

## 🚀 Installation

### Windows (Recommended)

1. **Run the installer**:
   ```cmd
   install-skills.bat
   ```

2. **Verify installation**:
   ```cmd
   test-skills.bat
   ```

3. **Restart Claude Code** if it's running

### Manual Installation

1. Copy the `.md` files to your skills directory:
   ```cmd
   copy content-creator-x.md %USERPROFILE%\.claude\skills\
   copy prompt-generator-nano.md %USERPROFILE%\.claude\skills\
   copy social-engagement-x.md %USERPROFILE%\.claude\skills\
   ```

2. Restart Claude Code

---

## 🧪 Testing

Run the test script to verify all skills are properly installed:

```cmd
test-skills.bat
```

This will:
- Check if skills exist in the correct directory
- Verify file sizes (non-empty)
- Provide installation status

---

## 📦 Uninstallation

To remove all skills:

```cmd
uninstall-skills.bat
```

Or manually delete from `%USERPROFILE%\.claude\skills\`:
- `content-creator-x.md`
- `prompt-generator-nano.md`
- `social-engagement-x.md`

---

## 🔄 Integration & Workflows

### Content Creation Workflow

```bash
# 1. Ideation
/brainstorming 生成关于AI工具的10个内容创意

# 2. Content Creation
/content-creator-x 为AI工具评测创作一条爆款推文

# 3. Visual Design
/prompt-generator-nano 生成科技感产品展示图

# 4. Engagement
/social-engagement-x 为这条推文生成5条评论

# 5. Analysis
/systematic-debugging 分析这条推文的数据表现
```

### Parallel Processing

```bash
/dispatching-parallel-agents 同时创作内容和生成视觉
```

### Complete Social Media Strategy

```bash
# For a new account
/content-creator-x 为AI编程教学账号制定完整定位策略

# For daily content
/content-creator-x 今天分享一个Python技巧

# For engagement boost
/social-engagement-x 为这条热门讨论生成3条评论
```

---

## 📊 Skill Comparison

| Feature | content-creator-x | prompt-generator-nano | social-engagement-x |
|---------|-------------------|----------------------|---------------------|
| **Primary Use** | Post creation | Image prompts | Comment generation |
| **Output Format** | Markdown strategy | Structured prompt | 5 comments + review |
| **Complexity** | High (5 layers) | Medium (5 parts) | Medium (3 frameworks) |
| **Best For** | Content strategy | Visual content | Community building |
| **Learning Curve** | Steep | Moderate | Easy |
| **Time Investment** | 10-30 min/post | 2-5 min/prompt | 1-2 min/comment set |

---

## 💡 Best Practices

### For content-creator-x
- Always start with positioning layer for new accounts
- Use data from previous posts to inform iteration layer
- Keep emotional tracks consistent across content series
- Focus on 3 key variables per optimization cycle

### For prompt-generator-nano
- Always specify aspect ratio for intended use
- Include physical details (skin texture, materials) for realism
- Use negative constraints to avoid AI artifacts
- Reference real photographers/styles for consistency

### For social-engagement-x
- Write like a real person, not a bot
- Keep comments concise (15-50 characters)
- Post within 30 minutes for maximum visibility
- Mix comment types for natural engagement

---

## 🎓 Learning Resources

### Internal Skills
- `brainstorming` - Generate creative ideas
- `writing-plans` - Create structured plans
- `systematic-debugging` - Analyze performance
- `dispatching-parallel-agents` - Parallel task execution

### External Frameworks
- **STEPPS** (Social Currency, Triggers, Emotion, Publicity, Practical Value, Stories)
- **5-Layer Content Framework** (Positioning, Altruism, Content, Spread, Iteration)
- **6-Axis Visual Description** (Subject, Action, Environment, Composition, Light, Style)

---

## 🔧 Troubleshooting

### Skills not appearing in Claude Code
- **Solution**: Restart Claude Code completely
- **Check**: Verify files exist in `%USERPROFILE%\.claude\skills\`

### "Command not found" error
- **Solution**: Check skill name spelling (case-sensitive)
- **Example**: Use `/content-creator-x` not `/Content-Creator-X`

### Skills not working as expected
- **Solution**: Provide more context in your request
- **Example**: Instead of "create content", use "create content about AI tools for developers"

### File permission errors
- **Solution**: Run install script as administrator
- **Alternative**: Manually copy files with admin privileges

---

## 📈 Version History

### 1.0.0 (2026-01-26)
- Initial release
- 3 fully documented skills
- Installation/uninstallation scripts
- Comprehensive documentation
- MIT License

---

## 🤝 Contributing

These skills are open source under MIT License. Feel free to:
- Modify for your specific needs
- Share with others
- Create derivative works

---

## 📧 Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify installation with `test-skills.bat`
3. Review the skill documentation in each `.md` file

---

## 🎯 Quick Reference

### Installation
```cmd
install-skills.bat
```

### Testing
```cmd
test-skills.bat
```

### Uninstallation
```cmd
uninstall-skills.bat
```

### Common Commands
```bash
/content-creator-x [your request]
/prompt-generator-nano [your request]
/social-engagement-x [your request]
```

---

**End of Documentation** | Generated 2026-01-26
