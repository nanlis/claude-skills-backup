---
name: spark-x-learning
description: Generate content directions for X/Twitter (Chinese) by learning from high-performing posts and applying proven strategies. Use when the user needs help with: (1) Creating X/Twitter content in Chinese, (2) Developing post ideas or angles, (3) Planning series content (intro + A1/A2/A3), (4) Improving content strategy based on performance data, (5) Analyzing what makes posts successful, (6) Deciding between multiple content approaches, or (7) Writing posts, quotes, or threads for Chinese X/Twitter audience.
---

# Spark X Learning

Generate 3 content directions for X/Twitter posts by learning from viral patterns and applying user-specific strategies.

## Core Capabilities

1. **Direction Generation** - Provide 3 distinct content angles with strategy rationale
2. **Pattern Learning** - Continuously learn from high-performing posts
3. **Performance Tracking** - Record and analyze post outcomes
4. **Personal Style** - Maintain user's authentic voice and patterns

## Quick Start

### Generate Content Directions

Use `spark_three.py` to get 3 content directions for a topic:

```bash
# Original topic
python scripts/spark_three.py --topic "Gemini 2.5 Flash发布" --context "比Pro快3倍，价格便宜50%"

# Quote-based series
python scripts/spark_three.py \
  --topic "提示词优化" \
  --quote-url "https://x.com/xxx/status/xxx" \
  --angle "我用这个方法测试了10个产品"
```

Output includes:
- 3 directions (suspense/empathy/surprise strategies)
- Relevant examples from top posts
- Strategy recommendations
- Series planning guidance

### Track Performance

After publishing, record results:

```bash
python scripts/track_performance.py \
  --post-id "20178877..." \
  --views 5000 \
  --likes 20 \
  --strategy "suspense"
```

This updates:
- Performance database
- Top posts collection (if views > 1000)
- Strategy effectiveness stats

## Content Types

### Series Content (Default)

Most content should be series:
- **Intro (A)**: Create curiosity, promise specific points
- **A1/A2/A3**: Quote parent, expand one point each
- **Adaptation**: Adjust based on comment feedback

Exception: Commercial posts that cannot quote self.

### Standalone Content

For special cases:
- Commercial partnerships
- Breaking news requiring immediacy
- Complete standalone narratives

## Strategy Selection

### When to Use Each

**Suspense Strategy:**
- Unexpected discoveries
- Counter-intuitive findings
- Risk warnings with payoff

**Empathy Strategy:**
- Universal pain points
- Relatable struggles
- Problem-solution narratives

**Surprise Strategy:**
- Testing new tools
- Unexpected results
- Real-time discoveries

See [references/writing_strategies.md](references/writing_strategies.md) for detailed patterns.

## Writing Guidelines

### Voice Consistency

Maintain personal DNA patterns:
- Opening phrases: "伙伴们", "天呐", "没想到"
- Metaphors for abstractions
- Conversational tone with authenticity
- 2-3 emojis maximum

See [references/user_dna.md](references/user_dna.md) for complete language profile.

### Algorithm Compliance

Follow 2026 X algorithm rules:
- Avoid negative feedback triggers
- Use 0-2 hashtags maximum
- Prioritize authentic voice over polish
- Focus on depth over vanity metrics

See [references/x_algorithm_2026.md](references/x_algorithm_2026.md) for full guidelines.

## Workflow

### Creating New Content

1. **Generate directions:**
   ```bash
   python scripts/spark_three.py --topic "your topic"
   ```

2. **Review output:**
   - Compare 3 directions
   - Check relevant examples
   - Consider series vs. standalone

3. **Write post:**
   - Choose one direction
   - Apply your DNA patterns
   - Maintain authenticity

4. **Publish and track:**
   - Post to X
   - Run `track_performance.py`

### Iterating on Strategy

1. **Review performance:**
   ```bash
   # Check database
   cat data/performance.json
   ```

2. **Identify patterns:**
   - Which strategies perform best?
   - What topics resonate?
   - Which examples to emulate?

3. **Update approach:**
   - Focus on high-performing strategies
   - Refine voice consistency
   - Test new patterns

## Data Files

### Learning Database

**Location:** `data/performance.json`

Tracks:
- All published posts
- Strategy effectiveness
- Average views by strategy
- Performance trends

### Top Posts Collection

**Location:** `assets/your_top_posts.json`

Contains:
- Top 50 posts by views
- Strategy metadata
- Narrative patterns
- Hook types

Auto-updated when tracking posts with 1000+ views.

## Best Practices

### Do

- Run `spark_three.py` before writing (not after)
- Choose ONE direction, don't mix strategies
- Track ALL published posts (build learning data)
- Review top posts regularly for inspiration
- Maintain authentic voice (imperfection > polish)

### Don't

- Don't use generated text verbatim (it's directions, not drafts)
- Don't skip performance tracking (breaks learning loop)
- Don't mix multiple strategies in one post
- Don't over-optimize for vanity metrics
- Don't sacrifice authenticity for "perfect" copy

## Integration with Hot Topics

This skill focuses on **how to write** (angles, strategies, voice).

For **what to write about** (trending topics, hot news), integrate with hot-radar or similar trending topic skills.

Example workflow:
```bash
# Get trending topics (from hot-radar skill)
python hot-radar/fetch_trends.py

# Generate directions for selected topic
python spark-x-learning/scripts/spark_three.py --topic "selected trend"
```

## Troubleshooting

### No Relevant Examples Found

**Cause:** Topic is new or outside historical content area

**Solution:**
- Generate directions anyway (strategies still apply)
- Check `assets/benchmark_accounts.txt` for similar content
- Build new examples by publishing and tracking

### Low Performance on Published Posts

**Cause:** Multiple factors (timing, topic, execution)

**Solution:**
1. Review [references/x_algorithm_2026.md](references/x_algorithm_2026.md)
2. Check if post triggered negative feedback
3. Compare with top posts structure
4. Verify authentic voice (not corporate)
5. Test different strategies

### Strategy Confusion

**Cause:** Mixing multiple narrative patterns

**Solution:**
- Stick to ONE strategy per post
- Review strategy definitions in [references/writing_strategies.md](references/writing_strategies.md)
- Study examples in `assets/your_top_posts.json`

## Limitations

This skill provides:
- Content directions (not finished copy)
- Strategy recommendations (not guaranteed results)
- Pattern learning (not formulas)

You must:
- Write the actual content yourself
- Apply strategies with personal judgment
- Adapt to real-time feedback
- Maintain authentic voice

**The skill accelerates ideation, not automation.**

## File Structure

```
spark-x-learning/
├── SKILL.md (this file)
├── scripts/
│   ├── spark_three.py          # Generate 3 directions
│   └── track_performance.py    # Record post outcomes
├── references/
│   ├── writing_strategies.md   # Transferable patterns
│   ├── x_algorithm_2026.md     # Platform rules
│   └── user_dna.md             # Personal voice profile
├── assets/
│   ├── your_top_posts.json     # Top 50 posts
│   └── benchmark_accounts.txt  # Accounts to learn from
└── data/
    └── performance.json        # Tracking database
```

## Evolution

This skill improves through usage:
- Performance tracking builds learning data
- Top posts collection grows
- Strategy effectiveness becomes measurable
- Voice consistency improves

**The more you use and track, the better it gets.**
