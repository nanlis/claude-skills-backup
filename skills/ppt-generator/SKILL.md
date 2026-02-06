---
name: ppt-generator
description: Convert text content into beautiful HTML PPT presentations. Based on the Luminous Manuscript design system, supports keyboard navigation, page transition animations, download functionality, and other interactive features. Use when creating presentations from text content.
license: MIT
metadata:
  version: 2.0.0
  author: Skill-Prompt-Generator System
  category: productivity
  domain: presentation-generation
  updated: 2026-01-27
  frameworks: TailwindCSS, html2canvas
  fonts: Noto Serif SC, Poppins
---

# PPT Generator

Convert text content into beautiful HTML PPT presentations based on the Luminous Manuscript design system.

## Keywords

PPT, presentation, slide, HTML, TailwindCSS, Luminous Manuscript, glassmorphism, design system, presentation generator, 演示文稿, 幻灯片

## Quick Start

### Basic Usage
```bash
/ppt-generator 把 product_intro.md 做成 PPT
```

### Generate from Theme
```bash
/ppt-generator 生成一个关于 AI 技术的 PPT
```

### With Custom Output Name
```bash
/ppt-generator 把 report.md 做成 PPT，保存为 annual_report.html
```

### Quick PPT
```bash
/ppt-generator 帮我做个 PPT
```

## Core Capabilities

### 1. Content Parsing & Structuring
**Focus:** Parse and structure text content for presentation format

**Process:**
- **Title Recognition**: Extract main title and section headers
- **Section Division**: Split content into logical pages
- **Bullet Extraction**: Convert list items to presentation points
- **Quote Handling**: Format quoted text with special styling
- **Page Planning**: Optimize content distribution across slides

**Content Structure Rules:**
- `# Title` → Main title (封面)
- `## Section` → New pages
- `- Item` → Bullet points (max 3-5 per page)
- `> Quote` → Important statements with special styling

### 2. Design System Application
**Focus:** Apply "Luminous Manuscript" design specifications

**Design Philosophy:**
- **Structural Contrast**: Clear visual hierarchy
- **Visual Hierarchy**: Information organized by importance
- **Information Visualization**: Data presented visually

**Visual Features:**
- **Glassmorphism**: Frosted glass cards with backdrop blur
- **Multi-layer Shadows**: 4-layer progressive shadows for depth
- **Gradients**: Text gradients, background gradients, decorative gradients
- **Animations**: Smooth page transitions, hover effects
- **Typography**: Responsive font sizing with optimal line height
- **White Space**: Ample padding and margins for breathing room

### 3. HTML Generation
**Focus:** Generate complete, self-contained HTML files

**Features:**
- **Structure**: Complete HTML5 document with CDN resources
- **Navigation**: Keyboard support (arrows + spacebar)
- **Interactivity**: Page switching, download buttons, indicators
- **Responsiveness**: Adapt to different screen sizes
- **Portability**: Single file, no server required

### 4. Attribution Management
**Focus:** Manage brand/ownership display on each slide

**Process:**
- **User Query**: Ask for attribution text before generation
- **Positioning**: Fixed top-right corner on every slide
- **Styling**: Consistent branding across all pages
- **Customization**: User-specified text or default

**⚠️ Important:** Always ask for attribution first!
```
"你希望在 PPT 右上角显示什么标记？"
```

## Technical Requirements

### Dependencies (CDN)
- **TailwindCSS**: `https://cdn.tailwindcss.com`
- **Google Fonts**: Noto Serif SC + Poppins
- **Font Awesome**: `https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css`
- **html2canvas**: `https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js`

### Allowed Tools
- `Read`: Read content files
- `Write`: Save HTML files
- `Edit`: Modify content if needed

### Browser Support
- Modern browsers (Chrome, Firefox, Safari, Edge)
- No server required - runs directly in browser
- Responsive design for different screen sizes
- Mobile-friendly navigation

## Design System - Luminous Manuscript

### Color System
**突破黑白灰限制** - Use color accents for visual impact:

| Color | Hex | Use Case |
|-------|-----|----------|
| Red | `#ef4444`, `#dc2626` | Importance, urgency, warnings |
| Blue | `#3b82f6`, `#2563eb` | Technology, professional, trust |
| Green | `#10b981`, `#059669` | Environment, success, growth |
| Orange | `#f97316`, `#ea580c` | Innovation, vitality, change |
| Purple | `#8b5cf6`, `#7c3aed` | High-end, creative, future |

**Color Application Strategy:**
1. **Colored Borders**: 2-4px colored borders on cards to categorize
2. **Colored Icons**: Font Awesome icons with theme colors
3. **Gradient Backgrounds**: Subtle gradients in decorative areas
4. **Accent Colors**: Key data, important text highlighted

### Layout System
**Grid Layout Priority** - Use Tailwind's grid system:

```html
<!-- 2/3 Split Layout -->
<div class="grid grid-cols-12 gap-8">
    <div class="col-span-5">Left Content</div>
    <div class="col-span-7">Right Content</div>
</div>

<!-- 4-Column Cards -->
<div class="grid grid-cols-4 gap-6">
    <div class="glass-card">Card 1</div>
    <div class="glass-card">Card 2</div>
    <div class="glass-card">Card 3</div>
    <div class="glass-card">Card 4</div>
</div>
```

**Card Design:**
```html
<div class="glass-card p-6 border-t-2 border-red-500">
    <div class="text-xs text-gray-400">CATEGORY</div>
    <h3 class="text-xl font-bold">标题</h3>
    <p class="text-gray-600">内容描述</p>
    <i class="fa-solid fa-icon text-gray-200 text-3xl"></i>
</div>
```

**Decorative Elements:**
- **Background Bars**: Pure color decorative bars on page edges
- **Gradient Areas**: Semi-transparent gradient backgrounds
- **Icon Watermarks**: Large semi-transparent icons as background

### Content Visualization

**Data Dashboard:**
```html
<div class="glass-card p-6 text-center">
    <div class="text-4xl font-light text-blue-900">150+</div>
    <div class="text-sm font-bold text-gray-600">虚拟服务器</div>
    <div class="text-xs text-gray-400">Virtual Servers</div>
</div>
```

**Visual Expressions:**
- **Cycle Diagrams**: Simple CSS-based cycles/flows
- **Progress Indicators**: Gradient bars or rings
- **Relationship Diagrams**: Nodes and connections

**Quote Highlighting:**
```html
<div class="bg-gray-50 border-t-2 border-black p-8 relative">
    <i class="fa-solid fa-quote-left absolute top-4 left-4 text-4xl text-gray-200"></i>
    <p class="text-xl font-bold text-center">"引用内容"</p>
    <div class="text-center text-xs">—— 引用来源</div>
</div>
```

### Typography System

**Structural Contrast:**
- **Chinese Titles**: Noto Serif SC, large size (text-4xl ~ text-7xl), bold (font-bold ~ font-black)
- **English/Data**: Poppins, small size (text-xs ~ text-xl), light (font-light ~ font-medium)
- **Auxiliary Info**: text-xs, text-gray-400, tracking-widest

**Font Hierarchy:**
```css
/* Main Title */
.title { font-size: clamp(2.5rem, 4vw, 4rem); font-weight: 900; }

/* Section Title */
.section-title { font-size: clamp(1.75rem, 3vw, 2.5rem); font-weight: 700; }

/* Card Title */
.card-title { font-size: 1.25rem; font-weight: 600; }

/* Body Text */
.body-text { font-size: 1rem; line-height: 1.75; }
```

### Page Templates

#### 1. Cover Page
```html
<div class="slide-container flex flex-col justify-between p-16">
    <!-- Top Bar -->
    <div class="flex justify-between border-b pb-4">
        <div class="text-xs text-gray-400">SUBTITLE</div>
        <div class="text-xs font-bold bg-gray-100 px-2">BRAND</div>
    </div>

    <!-- Main Title -->
    <div class="flex-1 flex flex-col justify-center">
        <div class="w-24 h-1 bg-black mb-8"></div>
        <h1 class="text-7xl font-black">主标题</h1>
        <p class="text-xl text-gray-500">副标题</p>
    </div>

    <!-- Bottom Info -->
    <div class="flex justify-between">
        <div class="glass-card p-4">项目信息</div>
        <i class="fa-solid fa-icon text-6xl text-gray-100"></i>
    </div>
</div>
```

#### 2. Content Page
```html
<div class="slide-container flex-col p-16">
    <!-- Title -->
    <div class="flex justify-between mb-12">
        <h2 class="text-4xl font-bold">章节标题</h2>
        <div class="text-xs font-bold bg-gray-100 px-2">BRAND</div>
    </div>

    <!-- Grid Layout Content -->
    <div class="grid grid-cols-2 gap-8">
        <div class="glass-card p-6 border-t-2 border-blue-500">
            <div class="text-xs text-gray-400">CATEGORY</div>
            <h3 class="text-xl font-bold">卡片标题</h3>
            <p class="text-gray-600">内容描述</p>
        </div>
        <!-- More cards -->
    </div>
</div>
```

#### 3. Data Page
```html
<div class="slide-container flex-col p-16">
    <h2 class="text-3xl font-bold mb-8">数据展示</h2>

    <!-- Data Dashboard -->
    <div class="grid grid-cols-4 gap-6">
        <div class="glass-card p-6 text-center">
            <div class="text-4xl font-light text-blue-900">150+</div>
            <div class="text-sm font-bold">指标名称</div>
        </div>
        <!-- More data cards -->
    </div>
</div>
```

## Usage Workflow

### Recommended Process
1. **Input**: User requests PPT generation
2. **Attribution**: Ask for brand/ownership text (MANDATORY)
3. **Content Source**: Read file or generate content outline
4. **Analysis**: Parse and structure content for presentation
5. **Design Application**: Apply "Luminous Manuscript" design system
6. **Generation**: Create complete HTML PPT
7. **Save**: Write file to disk
8. **Instructions**: Provide usage guidance

### Example Interactions

#### From Existing File
```
User: /ppt-generator 把 product_intro.md 做成 PPT

AI: 你希望在 PPT 右上角显示什么标记？（例如：公司名、日期、作者等）

User: 显示"归藏科技 2026"

AI: [Generates PPT with attribution "归藏科技 2026"]
```

#### From Theme
```
User: /ppt-generator 生成一个关于 AI 技术的 PPT

AI: 你希望在 PPT 右上角显示什么标记？

User: AI Research Lab

AI: [Generates PPT about AI technology]
```

#### Quick PPT
```
User: /ppt-generator 帮我做个 PPT

AI: 请提供内容，可以是：
1. 一个文件路径（如：report.md）
2. 主题或内容描述
3. 直接粘贴内容

你希望在 PPT 右上角显示什么标记？
```

## Quality Checklist

### Before Generation
- [ ] Asked for attribution text
- [ ] Read and analyzed content source
- [ ] Planned page structure (cover + content pages)
- [ ] Selected appropriate color scheme

### During Generation
- [ ] Applied colored borders/icons for visual impact
- [ ] Used Grid layout instead of simple lists
- [ ] Included data visualization elements
- [ ] Used card-based design for information grouping
- [ ] Added decorative elements (background bars, icon watermarks)
- [ ] Highlighted quotes with special styling
- [ ] Ensured font hierarchy (Serif for titles, Sans for data)
- [ ] Maintained ample white space

### After Generation
- [ ] Complete HTML structure with all CDN resources
- [ ] Keyboard navigation implemented
- [ ] Download functionality works
- [ ] Page indicator shows correctly
- [ ] Attribution appears on every slide
- [ ] File is self-contained (single HTML file)

## Common Issues & Solutions

### Q1: PPT looks too plain
**Solution:** Ensure you're applying the complete Luminous Manuscript design system:
- Add colored borders to cards
- Use glassmorphism effects
- Include decorative elements
- Apply proper typography hierarchy

### Q2: Content is too crowded
**Solution:** Split content across multiple slides:
- Max 3-5 bullet points per page
- One logical section per page
- Use grid layout for better organization

### Q3: Attribution not showing
**Solution:** Always ask for attribution first, then apply to every slide:
```html
<div class="absolute top-6 right-8 brand">[用户归属标记]</div>
```

### Q4: Navigation doesn't work
**Solution:** Ensure JavaScript is included and properly configured:
```javascript
document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') nextSlide();
    if (e.key === 'ArrowLeft') prevSlide();
});
```

## Best Practices

### ✅ DO (Should Do)
1. **Always Ask for Attribution First**
   - This is a mandatory requirement
   - Example: "你希望在 PPT 右上角显示什么标记？"

2. **Follow Content Structure Rules**
   - Use `# Title` for main title (封面)
   - Use `## Section` for new pages
   - Use `- Item` for bullet points (max 3-5 per page)
   - Use `> Quote` for important statements

3. **Apply Complete Design System**
   - Include all CDN resources
   - Implement multi-layer shadows
   - Use glassmorphism effects
   - Add smooth animations

4. **Optimize Page Layout**
   - 1 page: Cover (title + subtitle)
   - 2-N pages: Content (one section per page)
   - Last page: End page (optional)
   - Keep content concise (3-5 points max per page)

### ❌ DON'T (Should Not Do)
1. **Don't Skip Attribution Question**
   - ❌ Start generation without asking
   - ✅ Always ask first: "你希望在 PPT 右上角显示什么标记？"

2. **Don't Overcrowd Pages**
   - ❌ Too many points on one slide
   - ✅ Split content across multiple slides

3. **Don't Ignore Design Specifications**
   - ❌ Use default browser styles
   - ✅ Apply complete "Luminous Manuscript" system

4. **Don't Create Incomplete Files**
   - ❌ Missing CDN resources or scripts
   - ✅ Include all necessary dependencies

## Output Format

### HTML Structure
The skill generates a complete HTML file with:
- Complete HTML5 document structure
- CDN resources (TailwindCSS, Fonts, Font Awesome, html2canvas)
- Glassmorphism cards with multi-layer shadows
- Keyboard navigation (arrows + spacebar)
- Download buttons for each slide
- Page indicator
- Attribution on every slide

### File Characteristics
- **Single File**: All styles and scripts embedded
- **Portable**: No server required
- **Interactive**: Keyboard navigation, hover effects
- **Downloadable**: Individual slide download
- **Responsive**: Adapts to screen sizes

## References

- `references/design_system.md` - Complete Luminous Manuscript design specifications
- `references/page_templates.md` - HTML templates for different page types
- `references/quality_checklist.md` - Detailed quality verification steps

## License

MIT License - Free to use, modify, and distribute.
