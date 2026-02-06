---
name: user-learning
description: 用户使用学习模型 - 分析用户行为模式，优化技能触发词和权重，实现个性化的技能匹配和触发。
license: MIT
---

## 核心能力

### 1. 行为模式分析
- **专注**: 分析用户的使用模式和偏好
- **触发词**: 分析使用模式, 学习行为, 个性化优化
- **流程**: 数据收集 → 模式识别 → 趋势分析 → 优化建议

### 2. 触发词学习
- **专注**: 学习用户的触发词偏好和使用频率
- **触发词**: 学习触发词, 优化权重, 个性化匹配
- **流程**: 触发词收集 → 频率统计 → 权重调整 → 优化触发

### 3. 技能使用学习
- **专注**: 学习用户对技能的使用偏好和成功模式
- **触发词**: 学习技能使用, 成功模式, 优化选择
- **流程**: 使用数据 → 成功分析 → 模式学习 → 优化选择

### 4. 需求预测
- **专注**: 基于用户历史行为预测未来需求
- **触发词**: 预测需求, 智能推荐, 个性化服务
- **流程**: 历史分析 → 趋势预测 → 需求识别 → 主动推荐

## 数据收集和分析

### 收集的数据类型
- **触发数据**: 成功触发的技能、触发词、置信度
- **使用数据**: 技能使用频率、执行时间、成功率
- **反馈数据**: 用户确认、拒绝、修正、评价
- **上下文数据**: 对话历史、场景信息、用户背景

### 分析维度
- **时间维度**: 使用时间、执行时长、间隔
- **内容维度**: 触发词、需求描述、执行结果
- **行为维度**: 触发方式、选择模式、修正行为
- **效果维度**: 成功率、满意度、反馈质量

## 触发词学习

### 触发词权重优化
```python
class TriggerWeightLearner:
    def learn_from_usage(self, user, skill, trigger_words, success):
        # 根据使用成功与否调整触发词权重
        adjustment = 0.1 if success else -0.05
        for trigger in trigger_words:
            self.trigger_weights[user][skill][trigger] += adjustment

    def optimize_for_user(self, user):
        # 优化用户的个性化触发词权重
        for skill in self.trigger_weights[user]:
            # 归一化权重在 0-1 范围内
            total = sum(self.trigger_weights[user][skill].values())
            if total > 0:
                for trigger in self.trigger_weights[user][skill]:
                    self.trigger_weights[user][skill][trigger] /= total
```

### 触发词扩展
```python
class TriggerExpander:
    def find_synonyms(self, user, existing_trigger):
        # 发现用户常用的同义词和相关词
        user_context = self.user_context.get(user, {})
        related_words = []
        
        # 分析用户对话历史中的相关表达
        for history in user_context.get('history', []):
            if existing_trigger in history['text']:
                # 提取相关词汇
                extracted_words = self.extract_related_words(history['text'])
                related_words.extend(extracted_words)
        
        return list(set(related_words))
```

## 技能使用学习

### 技能选择优化
```python
class SkillSelectionLearner:
    def learn_preferences(self, user, task_context, selected_skill, success):
        # 学习用户在特定场景下的技能偏好
        scenario = self.context_classifier.classify(task_context)
        preference_score = 0.1 if success else -0.05
        
        if scenario not in self.skill_preferences[user]:
            self.skill_preferences[user][scenario] = {}
        
        if selected_skill not in self.skill_preferences[user][scenario]:
            self.skill_preferences[user][scenario][selected_skill] = 0.5
        
        self.skill_preferences[user][scenario][selected_skill] += preference_score
        self.skill_preferences[user][scenario][selected_skill] = max(0.1, min(0.9, self.skill_preferences[user][scenario][selected_skill]))
```

### 流程优化
```python
class FlowOptimizer:
    def learn_execution_patterns(self, user, flow_sequence, results):
        # 学习最佳执行流程
        for i, step in enumerate(flow_sequence):
            # 分析每个步骤的成功率和效率
            if results.get(i, {}).get('success'):
                self.flow_patterns[user][step['skill']] = {
                    'success_rate': results[i]['success_rate'],
                    'execution_time': results[i]['execution_time'],
                    'preference_score': self.skill_preferences[user].get(step['skill'], 0.5)
                }
    
    def recommend_optimized_flow(self, user, task_context):
        # 推荐优化后的执行流程
        scenario = self.context_classifier.classify(task_context)
        preferences = self.skill_preferences[user].get(scenario, {})
        
        # 基于成功率和用户偏好推荐流程
        recommended = []
        for skill, preferences in sorted(preferences.items(), key=lambda x: -x[1]):
            if skill in self.flow_patterns[user]:
                recommended.append({
                    'skill': skill,
                    'success_rate': self.flow_patterns[user][skill]['success_rate'],
                    'preference_score': preferences
                })
        
        return recommended
```

## 需求预测

### 基于历史的预测
```python
class DemandPredictor:
    def predict_based_on_history(self, user):
        # 基于用户历史行为预测需求
        history = self.user_context.get(user, {}).get('history', [])
        if not history:
            return None
        
        # 分析最近的需求模式
        recent_contexts = history[-5:][::-1]
        potential_demands = []
        
        for context in recent_contexts:
            # 分析需求类型和关键词
            demand_type = self.demand_classifier.classify(context['text'])
            potential_demands.append(demand_type)
        
        # 计算需求出现频率
        demand_counts = Counter(potential_demands)
        return [demand for demand, count in sorted(demand_counts.items(), key=lambda x: -x[1])]
```

### 上下文驱动的预测
```python
class ContextualPredictor:
    def predict_based_on_context(self, user, current_context):
        # 基于当前上下文预测需求
        history = self.user_context.get(user, {}).get('history', [])
        
        # 分析上下文关联的历史模式
        for i in range(len(history)-1, -1, -1):
            if self.context_similarity(history[i], current_context) > 0.7:
                next_context = history[i+1] if i+1 < len(history) else None
                if next_context:
                    return self.demand_classifier.classify(next_context['text'])
        
        return None
```

## 使用示例

### 场景1: 个性化触发词
```
用户A经常说"写个东西"来触发 content-creator-x
→ 系统学习到"写个东西"是有效的触发词
→ 调整该触发词的权重为高
→ 下次用户说"写个东西"时优先匹配 content-creator-x
```

### 场景2: 技能偏好
```
用户B在数据分析场景经常使用 twitter-analysis 而不是 competitive-ads-extractor
→ 系统学习到用户B的数据分选择偏好
→ 下次遇到数据分析任务时优先推荐 twitter-analysis
```

### 场景3: 需求预测
```
用户C最近经常使用 content-creator-x 创作关于AI的内容
→ 系统分析到这一模式
→ 下次用户提到"AI"时主动推荐相关内容创作技能
```

## 质量检查
- [ ] 是否正确收集了用户数据？
- [ ] 是否有效识别了使用模式？
- [ ] 是否准确预测了用户需求？
- [ ] 是否优化了触发词和技能选择？
- [ ] 是否提供了个性化的推荐？

## 隐私和安全

### 数据保护
- **最小化收集**: 只收集必要的数据
- **匿名化处理**: 不收集个人身份信息
- **数据加密**: 传输和存储加密
- **用户控制**: 提供数据删除和管理选项

### 学习透明度
- **解释机制**: 解释为什么推荐特定技能
- **调整选项**: 允许用户调整推荐结果
- **隐私设置**: 提供详细的隐私选项

## 未来优化

### 深度机器学习
- 使用更复杂的机器学习算法
- 支持深度学习和神经网络
- 实时学习和优化

### 多维度分析
- 整合更多数据源
- 分析时间序列数据
- 识别更复杂的行为模式

## 当前状态
- ✅ 基础行为分析已实现
- ✅ 触发词学习已创建
- 🔄 用户数据收集优化进行中
- ⏳ 高级预测功能待实现
