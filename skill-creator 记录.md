重启后测试

  使用以下命令测试新技能：

  # 测试 content-creator-x
  /content-creator-x 帮我创作一条关于AI工具的内容

  # 测试 prompt-generator-nano
  /prompt-generator-nano 生成一张科技感海报的提示词

  # 测试 social-engagement-x
  /social-engagement-x 为这条推文生成5条评论

  ---
  自动触发测试

  重启后，尝试在对话中提到以下关键词，观察技能是否自动触发：

  content-creator-x 触发词：
  - 定位, 赛道, 差异化, 个人品牌
  - 内容, 钩子, 情绪, 结构
  - 传播, 迭代, 数据, 优化

  prompt-generator-nano 触发词：
  - 提示词, nano, banana, 生图
  - 六轴, 画面, 描述
  - 物理, 材质, 光学, 相机
  - 真实感, 皮肤, 毛孔, 瑕疵

  social-engagement-x 触发词：
  - 评论, 互动, STEPPS
  - 评论类型, 配比
  - 审查, 质量

  ---
  📋 重启后检查清单

  - 新技能是否出现在技能列表中？
  - 手动触发是否正常工作？
  - 自动触发是否按预期工作？
  - 参考文件是否可以按需加载？

  ---
  📝 如果遇到问题

  如果重启后技能未生效：

  1. 检查安装路径：
  ls ~/.claude/skills/
  2. 应该看到 content-creator-x/、prompt-generator-nano/、social-engagement-x/ 目录
  3. 检查文件结构：
  ls ~/.claude/skills/content-creator-x/
  4. 应该看到 SKILL.md 和 references/ 目录
  5. 重新安装：
  cp -r generated-skills/content-creator-x ~/.claude/skills/
  cp -r generated-skills/prompt-generator-nano ~/.claude/skills/
  cp -r generated-skills/social-engagement-x ~/.claude/skills/
  6. 重启 Claude Code 再次尝试