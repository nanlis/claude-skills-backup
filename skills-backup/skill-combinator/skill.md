---
name: skill-combinator
description: 技能组合器 - 自动识别任务的多个阶段，组合调用多个技能完成复杂任务，实现技能间的协同工作。
license: MIT
---

## 核心能力

### 1. 任务分解
- **专注**: 将复杂任务分解为多个阶段
- **触发词**: 组合, 流程, 链式, 多步骤
- **流程**: 分析任务 → 识别阶段 → 匹配技能

### 2. 技能匹配
- **专注**: 为每个阶段匹配最合适的技能
- **触发词**: 匹配, 选择, 搭配
- **流程**: 阶段分析 → 技能匹配 → 权重计算

### 3. 执行顺序
- **专注**: 确定技能执行顺序和依赖关系
- **触发词**: 顺序, 依赖, 流程
- **流程**: 依赖分析 → 顺序确定 → 执行调度

### 4. 结果传递
- **专注**: 在技能间传递执行结果
- **触发词**: 传递, 数据, 上下文
- **流程**: 结果收集 → 格式转换 → 下一阶段

## 常见任务流程

### 内容创作流程
**任务**: "帮我创作并推广一条关于AI工具的推文"
1. **内容创作**: content-creator-x (生成推文内容)
2. **图像设计**: prompt-generator-nano (生成配图)
3. **社交互动**: social-engagement-x (生成评论回复)

### 学习规划流程  
**任务**: "帮我学习Python并制定完整计划"
1. **学习规划**: universal-learner (制定学习路线)
2. **资源推荐**: learner-skill (推荐学习资源)
3. **进度管理**: domain-classifier (分类学习内容)

### 产品分析流程
**任务**: "分析竞品广告并制定营销策略"
1. **竞品分析**: competitive-ads-extractor (分析竞品广告)
2. **市场分析**: marketing-skill (制定营销策略)
3. **内容创作**: content-creator-x (创作营销内容)

### 数据分析流程
**任务**: "分析我的Twitter数据并优化内容"
1. **数据分析**: twitter-analysis (分析数据)
2. **内容优化**: content-creator-x (优化内容策略)
3. **互动策略**: social-engagement-x (调整互动方法)

## 触发模式

### 直接组合触发
```
用户: "帮我创作并推广一条关于AI的推文"
系统: 检测到多阶段任务 → 自动组合技能
→ content-creator-x → prompt-generator-nano → social-engagement-x
```

### 阶段式触发
```
用户1: "帮我写一条AI工具的推文"
系统1: 使用 content-creator-x 完成

用户2: "给它配个图"
系统2: 使用 prompt-generator-nano 完成

用户3: "生成评论回复"
系统3: 使用 social-engagement-x 完成
```

### 自动识别组合
```
用户: "帮我学习Python"
系统: 自动识别为学习任务 → 组合 universal-learner + learner-skill + domain-classifier
```

## 技能组合策略

### 1. 串行组合
- **适用**: 任务有明确依赖关系
- **模式**: 技能1 → 技能2 → 技能3
- **示例**: 创作 → 设计 → 推广

### 2. 并行组合
- **适用**: 任务阶段可以并行执行
- **模式**: 技能1
          技能2
          技能3
- **示例**: 分析竞品 + 分析用户 + 分析市场

### 3. 嵌套组合
- **适用**: 复杂任务包含子任务
- **模式**: 技能1 → (技能2.1 → 技能2.2) → 技能3
- **示例**: 产品规划 → (需求分析 → 功能设计) → 开发计划

### 4. 条件组合
- **适用**: 根据条件选择不同路径
- **模式**: 技能1 → [条件A: 技能2.1, 条件B: 技能2.2] → 技能3
- **示例**: 用户细分 → [新用户: 入门内容, 老用户: 进阶内容]

## 结果传递机制

### 1. 自动结果传递
```python
# 内容创作结果 → 图像设计
tweet_content = content-creator-x.execute()
image_prompt = prompt-generator-nano.generate_prompt(tweet_content)
prompt-generator-nano.execute(image_prompt)
```

### 2. 手动结果传递
```python
# 允许用户修改中间结果
tweet_content = content-creator-x.execute()
user_modified_content = user.edit(tweet_content)
prompt-generator-nano.execute(user_modified_content)
```

### 3. 上下文传递
```python
# 保留任务上下文信息
context = {
    "topic": "AI工具",
    "target_audience": "开发者",
    "style": "专业技术",
    "tweet_content": tweet_content,
    "image_prompt": image_prompt
}
social-engagement-x.execute(context)
```

## 使用示例

### 场景1: 完整推文制作
```
用户: "帮我创作并推广一条关于AI代码生成工具的推文"
系统: 检测到多阶段任务
1. 使用 content-creator-x 生成推文内容
2. 使用 prompt-generator-nano 生成配图提示词
3. 询问用户是否需要生成图片
4. 如果需要，调用图像生成服务
5. 使用 social-engagement-x 生成评论回复
```

### 场景2: 学习计划制定
```
用户: "帮我制定一个完整的Python学习计划"
系统: 自动识别为学习任务
1. 使用 universal-learner 制定学习路线
2. 使用 learner-skill 推荐学习资源
3. 使用 domain-classifier 分类学习内容
4. 生成完整的学习规划文档
```

### 场景3: 产品分析报告
```
用户: "帮我分析竞品广告并制定营销策略"
系统: 自动识别为产品分析任务
1. 使用 competitive-ads-extractor 分析竞品广告
2. 使用 marketing-skill 分析市场趋势
3. 使用 content-creator-x 创作营销内容
4. 生成综合分析报告
```

## 质量检查
- [ ] 是否正确识别了任务阶段？
- [ ] 是否选择了合适的技能组合？
- [ ] 是否正确传递了结果？
- [ ] 是否考虑了执行顺序？
- [ ] 是否有错误恢复机制？

## 技术实现

### 1. 任务分析引擎
```python
class TaskAnalyzer:
    def analyze(self, task):
        stages = self.identify_stages(task)
        skills = self.match_skills(stages)
        dependencies = self.analyze_dependencies(stages)
        return {
            'stages': stages,
            'skills': skills,
            'dependencies': dependencies
        }
```

### 2. 技能组合优化
```python
class SkillCombinator:
    def optimize(self, task_analysis):
        # 使用图论算法优化执行顺序
        graph = self.build_dependency_graph(task_analysis)
        optimal_order = self.topological_sort(graph)
        return optimal_order
```

### 3. 执行调度
```python
class ExecutionScheduler:
    def schedule(self, task_analysis, optimal_order):
        # 基于依赖关系调度执行
        results = {}
        for step in optimal_order:
            result = step.skill.execute(results)
            results[step.id] = result
        return results
```

## 优势

1. **简化复杂任务**: 自动分解和组合技能
2. **提高效率**: 减少用户操作步骤
3. **质量保证**: 专业技能的组合应用
4. **一致性**: 保持任务流程的一致性
5. **可维护性**: 模块化的技能组合

## 未来优化

### 机器学习优化
- 基于历史数据优化技能组合
- 学习用户偏好的组合方式
- 预测最佳技能搭配

### 实时优化
- 根据执行结果动态调整组合
- 支持运行时修改技能选择
- 自适应任务变化

## 当前状态
- ✅ 基础技能组合已实现
- ✅ 常见任务流程已定义
- 🔄 触发和调度优化进行中
- ⏳ 高级优化功能待实现
