# prompt-generator-nano

**Version**: 1.0.0
**License**: MIT
**Author**: Generated Skill
**Category**: AI Art / Prompt Engineering

## Description

专精于Nano Banana Pro的提示词生成，五段式结构 + 六轴画面描述。

This skill specializes in creating professional-grade prompts for Nano Banana Pro (AI image generation), using a structured 5-part framework and 6-axis visual description system to generate photorealistic images with physical consistency.

## Core Capabilities

### 1. 五段式结构 (5-Part Structure)
- **Focus**: Task declaration + Visual description + Reference materials + Output requirements + Negative constraints
- **Triggers**: 提示词, nano, banana, 生图
- **Process**:
  - **① Task Declaration**: Generation type + Purpose + Style + Composition reference
  - **② Visual Description**: 6-axis complete description (Subject/Action/Environment/Composition/Light/Style)
  - **③ Reference Materials**: Image references and consistency requirements
  - **④ Output Requirements**: Generation count + Resolution + Aspect ratio
  - **⑤ Negative Constraints**: Avoided errors and issues

### 2. 六轴画面描述 (6-Axis Visual Description)
- **Focus**: Subject/Action/Environment/Composition/Light/Style
- **Triggers**: 六轴, 画面, 描述
- **Process**:
  - **Subject**: Age/gender/appearance/temperament, skin texture, bone structure
  - **Action**: What are they doing? Expression? Interaction object?
  - **Environment**: Indoor/outdoor? Key background elements?
  - **Composition**: Shot type/angle/aspect ratio
  - **Light**: Key light/Fill light/Color temperature/Time
  - **Style**: Real photo/illustration? Atmosphere?

### 3. 物理自洽 (Physical Consistency)
- **Focus**: Material + Optical logic + Camera feel
- **Triggers**: 物理, 材质, 光学, 相机
- **Process**:
  - **Material**: Skin moisture, wet hair texture, stone grain, tile seams
  - **Optical Logic**: Key + Fill + Color temperature relationship, reject HDR
  - **Camera Feel**: Focal length/Aperture/Depth of field/Noise

### 4. 真实感增强 (Realism Enhancement)
- **Focus**: Skin details + Pores + Imperfections
- **Triggers**: 真实感, 皮肤, 毛孔, 瑕疵
- **Process**:
  - **Skin Details**: Visible pores with darker colors, fine lines and wrinkles
  - **Natural Imperfections**: Fine peach fuzz, natural blemishes
  - **Dryness**: Slight dryness on lips and nose

## Usage Examples

### Basic Portrait
```
/prompt-generator-nano 生成一张科技感海报的提示词
```

### Specific Scene
```
/prompt-generator-nano 生成一张室内设计师在工作台前的写实照片
```

### Product Photography
```
/prompt-generator-nano 生成一张智能手表的产品摄影，白色背景
```

### Artistic Style
```
/prompt-generator-nano 生成一张赛博朋克风格的夜景插画
```

## Output Format

The skill generates a complete Nano Banana prompt with:

```
## 任务宣言
[Generation type, purpose, style, composition reference]

## 画面描述
### 主体
[Age, gender, appearance, temperament, skin texture, bone structure]

### 动作
[What they're doing, expression, interaction]

### 环境
[Indoor/outdoor, key background elements]

### 构图
[Shot type, angle, aspect ratio]

### 光线
[Key light, fill light, color temperature, time]

### 风格
[Real photo/illustration, atmosphere]

## 参考素材
[Image references and consistency requirements]

## 输出要求
[Generation count, resolution, aspect ratio]

## 负面约束
[Avoided errors and issues]
```

## Integration

### Recommended Workflow
1. **Ideation**: Use `brainstorming` for visual concepts
2. **Prompt Generation**: Use `prompt-generator-nano` for structured prompts
3. **Image Generation**: Use with Nano Banana Pro
4. **Review**: Use `prompt-xray` to analyze generated images

### Parallel Processing
```bash
/dispatching-parallel-agents 同时生成多个视觉方案
```

## Technical Details

### Dependencies
- None (pure prompt-based skill)

### Compatibility
- Claude Code
- Claude Desktop
- Any Claude client with skill support

### Best Practices
- Always specify aspect ratio for intended use case
- Include physical details for photorealism
- Use negative constraints to avoid common AI artifacts
- Reference real photographers/styles for consistency

### Version History
- **1.0.0** (2026-01-26): Initial release with 5-part structure and 6-axis system

## License

MIT License - Free to use, modify, and distribute.

## Related Skills

- `prompt-generator-nano`: Visual prompt creation
- `prompt-xray`: Image analysis and reverse engineering
- `prompt-master`: General prompt engineering
