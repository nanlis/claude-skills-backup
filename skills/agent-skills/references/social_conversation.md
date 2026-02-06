# Social Conversation Agent Skills

## Overview

The Social Conversation Agent provides executable skills for social interactions, extracted from 1950 notes. These skills help with chat openings, state diagnosis, and value display in social conversations.

## Skill 1: Chat Opening Generator (聊天开场白生成器)

### Purpose
Generate customized opening messages for social conversations based on context, relationship stage, and profile analysis.

### Input Parameters

#### context_type
**Type:** String
**Required:** Yes
**Options:** "陌生" | "朋友" | "暧昧"

**Description:** The relationship context with the contact.

- **陌生**: First contact, no prior interaction
- **朋友**: Acquaintance, some prior interaction
- **暧昧**: Romantic interest, ongoing flirtation

#### relationship_stage
**Type:** String
**Required:** Yes
**Options:** "刚加微信" | "聊过几次" | "有互动"

**Description:** The current stage of the relationship.

- **刚加微信**: Just added on WeChat, no conversation yet
- **聊有过几次**: Have chatted a few times
- **有互动**: Have some ongoing interaction

#### girl_profile
**Type:** Dictionary
**Required:** Yes
**Structure:** {"朋友圈特征": [String]}

**Description:** Analysis of the contact's social media profile.

**Common traits:**
- "自拍" - Selfie photos
- "美食" - Food photos
- "旅行" - Travel photos
- "无朋友圈" - No visible朋友圈

### Output Format

```json
{
  "success": true,
  "data": {
    "strategy_type": "表情包/撩人开场",
    "opening_examples": ["发一个可爱的表情包，然后说：'发现你的朋友圈很有意思'"],
    "profile_tips": ["可以夸赞审美/气质，避免直接说漂亮"],
    "recommended_topics": ["探店经历", "旅行话题"],
    "warning": "避免查户口式提问，保持轻松自然"
  },
  "metadata": {
    "context": "陌生",
    "stage": "刚加微信",
    "profile": {"朋友圈特征": ["美食", "旅行"]}
  }
}
```

### Strategy Types

#### 1. 表情包/撩人开场 (Playful Opening)
**Used for:** "陌生_刚加微信"

**Characteristics:**
- Uses emojis or playful stickers
- Light and casual tone
- Creates curiosity

**Examples:**
- "发一个可爱的表情包，然后说：'发现你的朋友圈很有意思'"
- "观察头像和昵称，找到切入点：'你的头像很有故事感'"

#### 2. 朋友圈观察开启话题 (Profile Observation)
**Used for:** "朋友_刚加微信"

**Characteristics:**
- References specific content from profile
- Shows attention to detail
- Creates natural conversation

**Examples:**
- "看到你发的[美食/旅行]照片，那个地方怎么样？"
- "你最近发的[内容]让我想起..."

#### 3. 升温话题 (Warming Topics)
**Used for:** "暧昧_有互动"

**Characteristics:**
- More personal and intimate
- Shows thoughtfulness
- Creates emotional connection

**Examples:**
- "突然想到你，今天遇到一件有趣的事..."
- "刚看到[某事物]，第一个想到你"

### Profile Analysis

#### Selfie Photos (自拍)
**Tips:**
- Can compliment taste/temperament
- Avoid directly saying "beautiful"
- Focus on style, composition, or mood

**Example compliments:**
- "你的穿搭很有品味"
- "这张照片的氛围感很好"
- "你的审美一直在线"

#### Food Photos (美食)
**Tips:**
- Talk about food preferences
- Share dining experiences
- Ask for recommendations

**Example topics:**
- "你喜欢什么口味的美食？"
- "我最近发现一家不错的店..."
- "你平时喜欢探店吗？"

#### Travel Photos (旅行)
**Tips:**
- Talk about travel experiences
- Find common destinations
- Share travel stories

**Example topics:**
- "你最喜欢哪个城市？"
- "我上次去[地方]的经历..."
- "有想去的地方吗？"

#### No朋友圈 (No Profile)
**Tips:**
- Start from daily life
- Show your own life
- Be genuine and authentic

**Example approaches:**
- "今天天气不错，你在干嘛？"
- "刚看到一个有趣的事，想分享给你"
- "最近在忙什么？"

### Usage Examples

#### Example 1: First Contact
```python
result = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["美食", "旅行"]}
})

print("Strategy:", result["data"]["strategy_type"])
print("Opening:", result["data"]["opening_examples"][0])
print("Topics:", result["data"]["recommended_topics"])
print("Warning:", result["data"]["warning"])
```

**Output:**
```
Strategy: 表情包/撩人开场
Opening: 发一个可爱的表情包，然后说：'发现你的朋友圈很有意思'
Topics: ['探店经历', '旅行话题']
Warning: 避免查户口式提问，保持轻松自然
```

#### Example 2: Friend Context
```python
result = registry.execute_skill("聊天开场白生成", {
    "context_type": "朋友",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["自拍", "美食"]}
})

print("Opening:", result["data"]["opening_examples"][0])
print("Tips:", result["data"]["profile_tips"])
```

**Output:**
```
Opening: 看到你发的美食照片，那个地方怎么样？
Tips: ['可以夸赞审美/气质，避免直接说漂亮', '聊美食偏好，分享探店经历']
```

#### Example 3: No Profile
```python
result = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["无朋友圈"]}
})

print("Opening:", result["data"]["opening_examples"][0])
print("Topics:", result["data"]["recommended_topics"])
```

**Output:**
```
Opening: 你的头像很有故事感
Topics: ['日常生活话题', '共同兴趣']
```

### Common Mistakes to Avoid

#### ❌ Mistake 1: Direct Compliment on Appearance
**Wrong:** "你真漂亮" / "美女"

**Why:** Too direct, lacks depth, common approach

**Right:** Compliment taste, style, or specific details
- "你的穿搭很有品味"
- "这张照片的氛围感很好"

#### ❌ Mistake 2: Interrogation Style
**Wrong:** "你多大了？" / "哪里人？" / "做什么工作？"

**Why:** Feels like an interview, creates pressure

**Right:** Share first, then ask
- "我最近在学摄影，看到你照片拍得不错"
- "我刚去了[地方]，你有去过吗？"

#### ❌ Mistake 3: Generic Opening
**Wrong:** "在吗？" / "你好" / "hi"

**Why:** Boring, easy to ignore

**Right:** Specific and interesting
- "发现你的朋友圈很有意思"
- "你的头像很有故事感"

### Best Practices

#### 1. Show Genuine Interest
- Reference specific content from profile
- Ask open-ended questions
- Listen actively to responses

#### 2. Be Natural and Casual
- Use conversational language
- Avoid formal expressions
- Add appropriate emojis

#### 3. Create Curiosity
- Don't reveal everything at once
- Leave room for follow-up
- Build anticipation

#### 4. Respect Boundaries
- Don't push too hard
- Read the room
- Adjust based on response

## Skill 2: Chat State Diagnosis (聊天状态诊断器)

### Purpose
Analyze chat state and provide actionable strategies based on response patterns.

### Input Parameters

#### response_text
**Type:** String
**Required:** Yes

**Description:** The contact's reply content.

#### response_time
**Type:** Integer
**Required:** Yes
**Unit:** Seconds

**Description:** Time taken to reply.

#### emoji_usage
**Type:** Float
**Required:** Yes
**Range:** 0-1

**Description:** Frequency of emoji usage in the response.

### Output Format

```json
{
  "data": {
    "state": "热情回复",
    "strategy": "快速升温/邀约测试",
    "risk_level": "低",
    "confidence_score": 0.8,
    "action_plan": [
      "1. 快速推进话题",
      "2. 测试邀约意愿",
      "3. 保持轻松氛围"
    ]
  }
}
```

### Chat States

#### 1. 热情回复 (Enthusiastic Response)
**Characteristics:**
- Quick response time (< 2 minutes)
- High emoji usage (> 0.5)
- Positive language
- Asks questions back

**Strategy:** 快速升温/邀约测试
- Move conversation forward quickly
- Test willingness to meet
- Maintain light atmosphere

**Risk Level:** Low

#### 2. 礼貌回复 (Polite Response)
**Characteristics:**
- Medium response time (2-10 minutes)
- Low emoji usage (0.1-0.3)
- Formal language
- Short answers

**Strategy:** 价值展示/话题引导
- Show your value
- Guide conversation topics
- Build connection gradually

**Risk Level:** Medium

#### 3. 冷淡回复 (Cold Response)
**Characteristics:**
- Long response time (> 10 minutes)
- Very low emoji usage (< 0.1)
- Short, one-word answers
- No questions back

**Strategy:** 暂停冷却/话题调整
- Give space
- Adjust topic
- Reduce frequency

**Risk Level:** High

#### 4. 模糊回复 (Vague Response)
**Characteristics:**
- Inconsistent response time
- Mixed emoji usage
- Unclear meaning
- Avoids direct answers

**Strategy:** 明确意图/直接沟通
- Ask clear questions
- State your intentions
- Seek clarity

**Risk Level:** Medium

### Action Plans

#### For Enthusiastic Response
1. **快速推进话题** - Move to more personal topics
2. **测试邀约意愿** - Suggest meeting casually
3. **保持轻松氛围** - Keep conversation fun
4. **展示更多 value** - Share interesting stories

#### For Polite Response
1. **价值展示** - Show your life and interests
2. **话题引导** - Find common interests
3. **逐步升温** - Increase interaction frequency
4. **观察反馈** - Monitor response patterns

#### For Cold Response
1. **暂停冷却** - Reduce contact frequency
2. **话题调整** - Change to lighter topics
3. **展示价值** - Share interesting content
4. **等待时机** - Wait for better moment

#### For Vague Response
1. **明确意图** - State your purpose clearly
2. **直接沟通** - Ask direct questions
3. **寻求 clarity** - Get clear answers
4. **Respect decision** - Accept if not interested

### Usage Examples

#### Example 1: Enthusiastic Response
```python
result = registry.execute_skill("聊天状态诊断", {
    "response_text": "哈哈，好啊！我也很喜欢那家店😊",
    "response_time": 45,
    "emoji_usage": 0.6
})

print("State:", result["data"]["state"])
print("Strategy:", result["data"]["strategy"])
print("Action Plan:", result["data"]["action_plan"])
```

**Output:**
```
State: 热情回复
Strategy: 快速升温/邀约测试
Action Plan: ['1. 快速推进话题', '2. 测试邀约意愿', '3. 保持轻松氛围']
```

#### Example 2: Polite Response
```python
result = registry.execute_skill("聊天状态诊断", {
    "response_text": "嗯，挺好的",
    "response_time": 300,
    "emoji_usage": 0.2
})

print("State:", result["data"]["state"])
print("Risk Level:", result["data"]["risk_level"])
```

**Output:**
```
State: 礼貌回复
Risk Level: 中
```

#### Example 3: Cold Response
```python
result = registry.execute_skill("聊天状态诊断", {
    "response_text": "哦",
    "response_time": 1200,
    "emoji_usage": 0.05
})

print("State:", result["data"]["state"])
print("Strategy:", result["data"]["strategy"])
```

**Output:**
```
State: 冷淡回复
Strategy: 暂停冷却/话题调整
```

### Response Time Analysis

#### Quick Response (< 2 minutes)
**Interpretation:**
- High interest
- Available to chat
- Prioritizes conversation

**Action:** Move forward

#### Medium Response (2-10 minutes)
**Interpretation:**
- Moderate interest
- Busy but responsive
- Polite engagement

**Action:** Build gradually

#### Slow Response (10-30 minutes)
**Interpretation:**
- Low priority
- Busy or disinterested
- Minimal engagement

**Action:** Reduce frequency

#### Very Slow Response (> 30 minutes)
**Interpretation:**
- Very low interest
- Avoiding conversation
- Not a priority

**Action:** Pause or move on

### Emoji Usage Analysis

#### High Usage (> 0.5)
**Interpretation:**
- Expressive and emotional
- Comfortable with conversation
- Positive engagement

**Action:** Match energy level

#### Medium Usage (0.1-0.3)
**Interpretation:**
- Reserved but engaged
- Professional or formal style
- Moderate interest

**Action:** Be respectful and patient

#### Low Usage (< 0.1)
**Interpretation:**
- Very formal or reserved
- Low emotional expression
- Possible disinterest

**Action:** Give space, be direct

### Common Patterns

#### Pattern 1: Quick + High Emoji
**Example:** "哈哈，好啊！😊👍"

**Interpretation:** Very interested, enthusiastic

**Action:** Move to next step (meetup suggestion)

#### Pattern 2: Slow + Low Emoji
**Example:** "嗯" (after 30 minutes)

**Interpretation:** Not interested, avoiding

**Action:** Give space, reduce contact

#### Pattern 3: Medium + Medium Emoji
**Example:** "挺好的，你呢？" (after 5 minutes)

**Interpretation:** Moderately interested, polite

**Action:** Continue building connection

### Best Practices

#### 1. Don't Overanalyze
- Look at patterns, not single responses
- Consider context
- Give time for natural flow

#### 2. Adjust Your Approach
- Match their energy level
- Respect their pace
- Be flexible

#### 3. Focus on Quality
- Meaningful conversations > frequency
- Genuine connection > forced interaction
- Mutual interest > one-sided pursuit

#### 4. Know When to Move On
- If consistently cold, consider moving on
- Don't chase indefinitely
- Value your time and energy

## Skill 3: Value Display Script (价值展示话术生成器)

### Purpose
Transform ordinary activities into high-value expressions that demonstrate desirable qualities.

### Input Parameters

#### current_activity
**Type:** String
**Required:** Yes

**Description:** The activity you're currently doing or describing.

#### target_value_type
**Type:** String
**Required:** Yes
**Options:** "事业心" | "生活品味" | "爱心" | "有趣"

**Description:** The type of value you want to display.

### Output Format

```json
{
  "data": {
    "original": "吃炒粉",
    "transformed": "在品尝地道美食，朋友推荐的排队名店",
    "value_type": "生活品味"
  }
}
```

### Value Types

#### 1. 事业心 (Career Ambition)
**Characteristics:**
- Professional achievement
- Career dedication
- Growth mindset
- Leadership qualities

**Transformation Examples:**
- "加班" → "在攻克一个重要项目，团队需要我的专业判断"
- "学习" → "持续提升专业能力，为下一个挑战做准备"
- "开会" → "和团队讨论战略规划，推动项目进展"

#### 2. 生活品味 (Life Taste)
**Characteristics:**
- Quality over quantity
- Appreciation for aesthetics
- Cultural knowledge
- Sophisticated preferences

**Transformation Examples:**
- "吃炒粉" → "在品尝地道美食，朋友推荐的排队名店"
- "喝咖啡" → "享受手冲咖啡的仪式感，探索不同产地风味"
- "看电影" → "欣赏一部独立电影，感受导演的独特视角"

#### 3. 爱心 (Kindness/Compassion)
**Characteristics:**
- Caring for others
- Empathy
- Generosity
- Emotional intelligence

**Transformation Examples:**
- "喂猫" → "照顾流浪猫，给它温暖的家"
- "捐款" → "支持有意义的公益项目"
- "陪伴" → "花时间陪伴需要关心的人"

#### 4. 有趣 (Interesting/Fun)
**Characteristics:**
- Creativity
- Humor
- Adventure
- Uniqueness

**Transformation Examples:**
- "打游戏" → "探索虚拟世界的奇妙冒险"
- "发呆" → "在思考人生的意义，灵感迸发"
- "逛街" → "发现城市角落的有趣小店"

### Transformation Principles

#### 1. Specificity Over Generality
**Bad:** "吃饭"
**Good:** "品尝朋友推荐的米其林餐厅"

#### 2. Sensory Details
**Bad:** "喝咖啡"
**Good:** "享受手冲咖啡的香气和层次感"

#### 3. Social Proof
**Bad:** "看电影"
**Good:** "和朋友一起看，讨论剧情"

#### 4. Aspiration
**Bad:** "休息"
**Good:** "充电，为明天的挑战做准备"

### Usage Examples

#### Example 1: Basic Transformation
```python
result = registry.execute_skill("价值展示话术", {
    "current_activity": "吃炒粉",
    "target_value_type": "生活品味"
})

print("Original:", result["data"]["original"])
print("Transformed:", result["data"]["transformed"])
print("Value Type:", result["data"]["value_type"])
```

**Output:**
```
Original: 吃炒粉
Transformed: 在品尝地道美食，朋友推荐的排队名店
Value Type: 生活品味
```

#### Example 2: Career Focus
```python
result = registry.execute_skill("价值展示话术", {
    "current_activity": "加班",
    "target_value_type": "事业心"
})

print("Transformed:", result["data"]["transformed"])
```

**Output:**
```
Transformed: 在攻克一个重要项目，团队需要我的专业判断
```

#### Example 3: Fun and Interesting
```python
result = registry.execute_skill("价值展示话术", {
    "current_activity": "发呆",
    "target_value_type": "有趣"
})

print("Transformed:", result["data"]["transformed"])
```

**Output:**
```
Transformed: 在思考人生的意义，灵感迸发
```

### Activity Transformations

#### Food & Drink
| Original | Transformed (生活品味) |
|----------|------------------------|
| 吃火锅 | 享受麻辣火锅的社交氛围，朋友聚会 |
| 喝奶茶 | 品尝手作奶茶，探索不同茶底风味 |
| 吃外卖 | 点了家常菜，怀念家乡味道 |
| 喝水 | 品尝矿泉水，感受不同产地风味 |

#### Entertainment
| Original | Transformed (有趣) |
|----------|---------------------|
| 看剧 | 沉浸式追剧，分析剧情走向 |
| 刷视频 | 发现有趣的内容创作者 |
| 听音乐 | 探索不同风格的音乐，放松心情 |
| 打游戏 | 在虚拟世界冒险，挑战自我 |

#### Daily Life
| Original | Transformed (生活品味) |
|----------|------------------------|
| 打扫卫生 | 整理空间，营造舒适生活环境 |
| 买菜 | 挑选新鲜食材，准备一顿美食 |
| 散步 | 漫步城市，发现街角风景 |
| 睡觉 | 享受高质量睡眠，恢复精力 |

#### Work & Study
| Original | Transformed (事业心) |
|----------|-----------------------|
| 上班 | 投入工作，创造价值 |
| 学习 | 持续学习，提升能力 |
| 开会 | 团队协作，推动进展 |
| 写报告 | 整理思路，输出成果 |

### Common Mistakes

#### ❌ Mistake 1: Over-Exaggeration
**Wrong:** "吃炒粉" → "在米其林餐厅享用精致料理"

**Why:** Unrealistic, loses authenticity

**Right:** "在品尝地道美食，朋友推荐的排队名店"

#### ❌ Mistake 2: Wrong Value Type
**Wrong:** "加班" → "在享受悠闲时光"

**Why:** Contradictory, confusing

**Right:** "在攻克一个重要项目，团队需要我的专业判断"

#### ❌ Mistake 3: Too Generic
**Wrong:** "吃饭" → "在吃饭"

**Why:** No transformation, pointless

**Right:** "在品尝地道美食，朋友推荐的排队名店"

### Best Practices

#### 1. Be Authentic
- Don't fabricate activities
- Stay true to yourself
- Find the value in what you actually do

#### 2. Match Context
- Consider your audience
- Adjust based on relationship
- Be appropriate for the situation

#### 3. Show, Don't Tell
- Describe the experience
- Use sensory details
- Let them infer the value

#### 4. Balance Humility and Confidence
- Don't brag
- Don't undersell
- Be naturally impressive

### Complete Examples

#### Example 1: Weekend Activity
```python
# Original: "周末在家休息"
result = registry.execute_skill("价值展示话术", {
    "current_activity": "周末在家休息",
    "target_value_type": "生活品味"
})

# Output: "享受难得的独处时光，给自己充电"
```

#### Example 2: Work Activity
```python
# Original: "准备明天的会议"
result = registry.execute_skill("价值展示话术", {
    "current_activity": "准备明天的会议",
    "target_value_type": "事业心"
})

# Output: "为重要会议做准备，确保每个细节都到位"
```

#### Example 3: Social Activity
```python
# Original: "和朋友聊天"
result = registry.execute_skill("价值展示话术", {
    "current_activity": "和朋友聊天",
    "target_value_type": "有趣"
})

# Output: "和朋友分享有趣的故事，碰撞思想火花"
```

## Integration with Other Skills

### Combined Workflow

#### 1. Chat Opening + Value Display
```python
# Generate opening
opening = registry.execute_skill("聊天开场白生成", {
    "context_type": "陌生",
    "relationship_stage": "刚加微信",
    "girl_profile": {"朋友圈特征": ["美食"]}
})

# Transform your activity
value = registry.execute_skill("价值展示话术", {
    "current_activity": "刚吃完饭",
    "target_value_type": "生活品味"
})

# Combine for natural conversation
message = f"{opening['data']['opening_examples'][0]}\n\n{value['data']['transformed']}"
```

#### 2. State Diagnosis + Action Plan
```python
# Diagnose state
diagnosis = registry.execute_skill("聊天状态诊断", {
    "response_text": "哈哈，好啊",
    "response_time": 60,
    "emoji_usage": 0.4
})

# Follow action plan
if diagnosis["data"]["state"] == "热情回复":
    # Move to meetup suggestion
    print("建议: 快速推进话题，测试邀约意愿")
```

## Troubleshooting

### Q1: Transformed Text Sounds Fake
**Solution:** Find authentic value in real activities, don't fabricate

### Q2: Wrong Value Type for Activity
**Solution:** Choose value type that naturally fits the activity

### Q3: Overthinking Single Response
**Solution:** Look at patterns over time, not single messages

### Q4: Can't Find Interesting Topics
**Solution:** Use profile analysis to find natural conversation starters

## Version History

### 1.0.0 (2026-01-27)
- Initial documentation
- Complete skill specifications
- Usage examples and best practices
