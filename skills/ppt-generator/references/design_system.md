# Luminous Manuscript Design System

## Overview

The Luminous Manuscript design system is a comprehensive visual framework for creating professional, visually impactful HTML PPT presentations. It combines modern design aesthetics with data visualization and information hierarchy.

## Design Philosophy

**"Professionalism is not about stacking elements, but about making information both beautiful and understandable through careful layout, appropriate colors, clear hierarchy, and effective visualization. Every design decision serves content delivery, and every visual element has a reason to exist."**

### Core Principles
1. **Structural Contrast**: Clear visual hierarchy through size, weight, and spacing
2. **Visual Hierarchy**: Information organized by importance and relationship
3. **Information Visualization**: Data presented in visually engaging ways

---

## I. Color System

### Breaking Beyond Black & White

Use color accents strategically to create visual impact:

| Color | Hex Codes | Use Cases |
|-------|-----------|-----------|
| **Red** | `#ef4444`, `#dc2626` | Importance, urgency, warnings, critical data |
| **Blue** | `#3b82f6`, `#2563eb` | Technology, professional, trust, technical content |
| **Green** | `#10b981`, `#059669` | Environment, success, growth, positive metrics |
| **Orange** | `#f97316`, `#ea580c` | Innovation, vitality, change, new features |
| **Purple** | `#8b5cf6`, `#7c3aed` | High-end, creative, future, premium content |

### Color Application Strategy

#### 1. Colored Borders
Use 2-4px colored borders on cards to categorize content:

```html
<!-- Red border for important/warning content -->
<div class="glass-card border-t-4 border-red-500">
    <h3>Critical Issue</h3>
</div>

<!-- Blue border for technical content -->
<div class="glass-card border-t-4 border-blue-500">
    <h3>Technical Specification</h3>
</div>

<!-- Green border for success/growth -->
<div class="glass-card border-t-4 border-green-500">
    <h3>Success Metrics</h3>
</div>
```

#### 2. Colored Icons
Font Awesome icons with theme colors:

```html
<i class="fa-solid fa-circle-exclamation text-red-500 text-2xl"></i>
<i class="fa-solid fa-code text-blue-500 text-2xl"></i>
<i class="fa-solid fa-arrow-trend-up text-green-500 text-2xl"></i>
```

#### 3. Gradient Backgrounds
Subtle gradients in decorative areas:

```html
<div class="bg-gradient-to-r from-blue-50 to-transparent p-8">
    <!-- Content -->
</div>
```

#### 4. Accent Colors
Key data and important text:

```html
<span class="text-red-600 font-bold">-25%</span>
<span class="text-green-600 font-bold">+150%</span>
```

---

## II. Layout System

### Grid Layout Priority

Use Tailwind's grid system for flexible, professional layouts:

#### 2/3 Split Layout
```html
<div class="grid grid-cols-12 gap-8">
    <div class="col-span-5">
        <div class="glass-card p-6">
            <h3>左侧内容</h3>
            <p>详细描述...</p>
        </div>
    </div>
    <div class="col-span-7">
        <div class="glass-card p-6">
            <h3>右侧内容</h3>
            <p>更多详细信息...</p>
        </div>
    </div>
</div>
```

#### 4-Column Cards
```html
<div class="grid grid-cols-4 gap-6">
    <div class="glass-card p-6 text-center">
        <div class="text-3xl font-bold text-blue-900">150+</div>
        <div class="text-sm">指标1</div>
    </div>
    <div class="glass-card p-6 text-center">
        <div class="text-3xl font-bold text-green-900">85%</div>
        <div class="text-sm">指标2</div>
    </div>
    <div class="glass-card p-6 text-center">
        <div class="text-3xl font-bold text-purple-900">24</div>
        <div class="text-sm">指标3</div>
    </div>
    <div class="glass-card p-6 text-center">
        <div class="text-3xl font-bold text-orange-900">99</div>
        <div class="text-sm">指标4</div>
    </div>
</div>
```

### Card Design

#### Glassmorphism Cards
```html
<div class="glass-card p-6 border-t-2 border-red-500">
    <div class="text-xs text-gray-400">CATEGORY</div>
    <h3 class="text-xl font-bold">卡片标题</h3>
    <p class="text-gray-600">内容描述</p>
    <i class="fa-solid fa-icon text-gray-200 text-3xl"></i>
</div>
```

**CSS Implementation:**
```css
.glass-card {
    background: rgba(255, 255, 255, 0.7);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(0, 0, 0, 0.08);
    box-shadow:
        0 1px 3px rgba(0, 0, 0, 0.1),
        0 4px 6px rgba(0, 0, 0, 0.05),
        0 10px 15px rgba(0, 0, 0, 0.03),
        0 20px 25px rgba(0, 0, 0, 0.02);
}
```

### Decorative Elements

#### Background Bars
```html
<!-- Left decorative bar -->
<div class="absolute left-0 top-0 bottom-0 w-2 bg-gradient-to-b from-blue-500 to-purple-500"></div>

<!-- Right decorative bar -->
<div class="absolute right-0 top-0 bottom-0 w-1 bg-gray-200"></div>
```

#### Gradient Areas
```html
<div class="bg-gradient-to-br from-blue-50 via-white to-purple-50 p-8 rounded-lg">
    <!-- Content -->
</div>
```

#### Icon Watermarks
```html
<i class="fa-solid fa-lightbulb text-9xl text-gray-100 absolute -bottom-10 -right-10"></i>
```

---

## III. Content Visualization

### Data Dashboard

Use large numbers with units and descriptions:

```html
<div class="glass-card p-6 text-center">
    <div class="text-4xl font-light text-blue-900">150+</div>
    <div class="text-sm font-bold text-gray-600">虚拟服务器</div>
    <div class="text-xs text-gray-400">Virtual Servers</div>
</div>
```

**Variations:**

#### Trend Indicators
```html
<div class="glass-card p-6">
    <div class="flex items-center justify-between">
        <div>
            <div class="text-3xl font-bold text-green-600">+25%</div>
            <div class="text-sm text-gray-600">增长率</div>
        </div>
        <i class="fa-solid fa-arrow-trend-up text-green-500 text-2xl"></i>
    </div>
</div>
```

#### Comparison Cards
```html
<div class="grid grid-cols-2 gap-4">
    <div class="glass-card p-6 text-center border-t-4 border-blue-500">
        <div class="text-2xl font-bold">100</div>
        <div class="text-xs text-gray-500">Before</div>
    </div>
    <div class="glass-card p-6 text-center border-t-4 border-green-500">
        <div class="text-2xl font-bold">250</div>
        <div class="text-xs text-gray-500">After</div>
    </div>
</div>
```

### Visual Diagrams

#### Simple Cycle/Flow
```html
<div class="flex items-center justify-center gap-4">
    <div class="glass-card p-4 text-center w-32">
        <i class="fa-solid fa-magnifying-glass text-blue-500 text-2xl mb-2"></i>
        <div class="text-xs">Research</div>
    </div>
    <i class="fa-solid fa-arrow-right text-gray-300"></i>
    <div class="glass-card p-4 text-center w-32">
        <i class="fa-solid fa-pen-ruler text-purple-500 text-2xl mb-2"></i>
        <div class="text-xs">Design</div>
    </div>
    <i class="fa-solid fa-arrow-right text-gray-300"></i>
    <div class="glass-card p-4 text-center w-32">
        <i class="fa-solid fa-code text-orange-500 text-2xl mb-2"></i>
        <div class="text-xs">Develop</div>
    </div>
</div>
```

#### Progress Indicators
```html
<div class="glass-card p-6">
    <div class="flex justify-between mb-2">
        <span class="text-sm font-bold">进度</span>
        <span class="text-sm text-gray-600">75%</span>
    </div>
    <div class="w-full bg-gray-200 rounded-full h-4">
        <div class="bg-gradient-to-r from-blue-500 to-purple-500 h-4 rounded-full" style="width: 75%"></div>
    </div>
</div>
```

### Quote Highlighting

#### Standard Quote
```html
<div class="bg-gray-50 border-t-2 border-black p-8 relative">
    <i class="fa-solid fa-quote-left absolute top-4 left-4 text-4xl text-gray-200"></i>
    <p class="text-xl font-bold text-center">"引用内容"</p>
    <div class="text-center text-xs mt-4">—— 引用来源</div>
</div>
```

#### Decorated Quote
```html
<div class="glass-card p-8 border-l-4 border-purple-500">
    <div class="flex items-start gap-4">
        <i class="fa-solid fa-quote-left text-purple-300 text-3xl mt-1"></i>
        <div>
            <p class="text-lg font-medium">"重要的引述内容"</p>
            <p class="text-sm text-gray-500 mt-2">—— 作者</p>
        </div>
    </div>
</div>
```

---

## IV. Typography System

### Structural Contrast

#### Chinese Typography
- **Font**: Noto Serif SC (Serif)
- **Titles**: Large size (text-4xl ~ text-7xl), Bold (font-bold ~ font-black)
- **Body**: Medium size (text-base ~ text-lg), Regular (font-normal)

#### English/Data Typography
- **Font**: Poppins (Sans-serif)
- **Data**: Small size (text-xs ~ text-xl), Light (font-light ~ font-medium)
- **Labels**: Extra small (text-xs), Gray (text-gray-400), Wide tracking

### Font Hierarchy

```css
/* Main Title - Cover Page */
.title {
    font-size: clamp(2.5rem, 4vw, 4rem);
    font-weight: 900;
    line-height: 1.1;
    letter-spacing: -0.02em;
}

/* Section Title - Content Pages */
.section-title {
    font-size: clamp(1.75rem, 3vw, 2.5rem);
    font-weight: 700;
    line-height: 1.2;
}

/* Card Title */
.card-title {
    font-size: 1.25rem;
    font-weight: 600;
    line-height: 1.4;
}

/* Body Text */
.body-text {
    font-size: 1rem;
    line-height: 1.75;
    color: #374151;
}

/* Auxiliary Text */
.aux-text {
    font-size: 0.75rem;
    color: #9ca3af;
    letter-spacing: 0.05em;
}
```

### Font Pairing Examples

#### Title + Body
```html
<h1 class="font-serif-sc text-6xl font-black text-gray-900">
    主标题
</h1>
<p class="font-sans-en text-lg text-gray-600 mt-4">
    Subtitle in Poppins
</p>
```

#### Data Display
```html
<div class="font-sans-en text-5xl font-light text-blue-900">
    150+
</div>
<div class="font-serif-sc text-sm font-bold text-gray-600">
    虚拟服务器
</div>
```

---

## V. Page Templates

### 1. Cover Page

```html
<div class="slide-container flex flex-col justify-between p-16">
    <!-- Top Bar -->
    <div class="flex justify-between border-b pb-4">
        <div class="text-xs text-gray-400 tracking-widest">SUBTITLE</div>
        <div class="text-xs font-bold bg-gray-100 px-3 py-1 rounded">BRAND</div>
    </div>

    <!-- Main Title Area -->
    <div class="flex-1 flex flex-col justify-center">
        <div class="w-24 h-1 bg-gradient-to-r from-blue-500 to-purple-500 mb-8"></div>
        <h1 class="font-serif-sc text-7xl font-black text-gray-900 leading-tight">
            主标题
        </h1>
        <p class="font-sans-en text-xl text-gray-500 mt-4">
            副标题或描述
        </p>
    </div>

    <!-- Bottom Info -->
    <div class="flex justify-between items-end">
        <div class="glass-card p-4">
            <div class="text-xs text-gray-400">项目信息</div>
            <div class="font-bold">详细说明</div>
        </div>
        <i class="fa-solid fa-rocket text-6xl text-gray-100"></i>
    </div>
</div>
```

### 2. Content Page

```html
<div class="slide-container flex-col p-16">
    <!-- Header -->
    <div class="flex justify-between items-center mb-12">
        <div>
            <h2 class="font-serif-sc text-4xl font-bold text-gray-900">
                章节标题
            </h2>
            <div class="w-12 h-1 bg-blue-500 mt-2"></div>
        </div>
        <div class="text-xs font-bold bg-gray-100 px-3 py-1 rounded text-gray-600">
            BRAND
        </div>
    </div>

    <!-- Grid Content -->
    <div class="grid grid-cols-2 gap-6">
        <div class="glass-card p-6 border-t-2 border-blue-500">
            <div class="text-xs text-gray-400 mb-2">CATEGORY</div>
            <h3 class="text-xl font-bold mb-2">卡片标题</h3>
            <p class="text-gray-600 text-sm">内容描述，详细说明要点。</p>
            <i class="fa-solid fa-circle-info text-blue-200 text-3xl absolute bottom-4 right-4"></i>
        </div>
        <div class="glass-card p-6 border-t-2 border-purple-500">
            <div class="text-xs text-gray-400 mb-2">CATEGORY</div>
            <h3 class="text-xl font-bold mb-2">卡片标题</h3>
            <p class="text-gray-600 text-sm">内容描述，详细说明要点。</p>
            <i class="fa-solid fa-star text-purple-200 text-3xl absolute bottom-4 right-4"></i>
        </div>
    </div>
</div>
```

### 3. Data Page

```html
<div class="slide-container flex-col p-16">
    <h2 class="font-serif-sc text-3xl font-bold mb-8 text-gray-900">
        数据展示
    </h2>

    <!-- Data Dashboard -->
    <div class="grid grid-cols-4 gap-6">
        <div class="glass-card p-6 text-center border-t-4 border-blue-500">
            <div class="font-sans-en text-4xl font-light text-blue-900">150+</div>
            <div class="font-serif-sc text-sm font-bold text-gray-600 mt-2">指标名称</div>
            <div class="text-xs text-gray-400">Description</div>
        </div>
        <div class="glass-card p-6 text-center border-t-4 border-green-500">
            <div class="font-sans-en text-4xl font-light text-green-900">85%</div>
            <div class="font-serif-sc text-sm font-bold text-gray-600 mt-2">指标名称</div>
            <div class="text-xs text-gray-400">Description</div>
        </div>
        <div class="glass-card p-6 text-center border-t-4 border-purple-500">
            <div class="font-sans-en text-4xl font-light text-purple-900">24</div>
            <div class="font-serif-sc text-sm font-bold text-gray-600 mt-2">指标名称</div>
            <div class="text-xs text-gray-400">Description</div>
        </div>
        <div class="glass-card p-6 text-center border-t-4 border-orange-500">
            <div class="font-sans-en text-4xl font-light text-orange-900">99</div>
            <div class="font-serif-sc text-sm font-bold text-gray-600 mt-2">指标名称</div>
            <div class="text-xs text-gray-400">Description</div>
        </div>
    </div>
</div>
```

### 4. Quote Page

```html
<div class="slide-container flex-col p-16">
    <div class="flex-1 flex items-center justify-center">
        <div class="glass-card p-12 border-l-8 border-purple-500 max-w-3xl">
            <i class="fa-solid fa-quote-left text-purple-300 text-5xl mb-6"></i>
            <p class="font-serif-sc text-2xl font-bold text-center leading-relaxed">
                "重要的引述内容，可以是名言、数据洞察或关键观点。"
            </p>
            <div class="text-center mt-8">
                <div class="text-sm text-gray-500">—— 作者或来源</div>
                <div class="text-xs text-gray-400 mt-1">职位或背景信息</div>
            </div>
        </div>
    </div>
</div>
```

### 5. End Page

```html
<div class="slide-container flex-col p-16">
    <div class="flex-1 flex flex-col justify-center items-center text-center">
        <div class="w-32 h-2 bg-gradient-to-r from-blue-500 to-purple-500 mb-8"></div>
        <h1 class="font-serif-sc text-5xl font-black text-gray-900 mb-4">
            感谢观看
        </h1>
        <p class="font-sans-en text-lg text-gray-500 mb-8">
            Questions & Discussion
        </p>
        <div class="glass-card p-6">
            <div class="text-sm text-gray-600">
                <i class="fa-solid fa-envelope mr-2"></i> contact@example.com
            </div>
            <div class="text-sm text-gray-600 mt-2">
                <i class="fa-solid fa-globe mr-2"></i> www.example.com
            </div>
        </div>
    </div>
</div>
```

---

## VI. Technical Specifications

### Required Resources (CDN)

```html
<!-- Tailwind CSS -->
<script src="https://cdn.tailwindcss.com"></script>

<!-- Google Fonts -->
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@300;600;900&family=Poppins:wght@200;300;400;500&display=swap" rel="stylesheet">

<!-- Font Awesome -->
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">

<!-- html2canvas (for download functionality) -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
```

### Core Styles

```css
/* Slide Container */
.slide-container {
    width: 1280px;
    height: 720px;
    background: #ffffff;
    position: relative;
    box-shadow: 0 20px 50px -12px rgba(0, 0, 0, 0.15);
    border-radius: 0px; /* Straight corners for easy screenshot */
    overflow: hidden;
}

/* Glassmorphism Card */
.glass-card {
    background: rgba(255, 255, 255, 0.7);
    backdrop-filter: blur(12px);
    border: 1px solid rgba(0, 0, 0, 0.08);
    border-radius: 8px;
    position: relative;
    overflow: hidden;
}

/* Multi-layer Shadows */
.glass-card {
    box-shadow:
        0 1px 3px rgba(0, 0, 0, 0.1),
        0 4px 6px rgba(0, 0, 0, 0.05),
        0 10px 15px rgba(0, 0, 0, 0.03),
        0 20px 25px rgba(0, 0, 0, 0.02);
}

/* Font Classes */
.font-serif-sc {
    font-family: 'Noto Serif SC', serif;
}

.font-sans-en {
    font-family: 'Poppins', sans-serif;
}

/* Navigation Buttons */
.nav-btn {
    position: fixed;
    bottom: 20px;
    padding: 12px 24px;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(0, 0, 0, 0.1);
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s;
}

.nav-btn:hover {
    background: white;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

#prevBtn {
    left: 20px;
}

#nextBtn {
    right: 20px;
}

/* Page Indicator */
.page-indicator {
    position: fixed;
    bottom: 20px;
    left: 50%;
    transform: translateX(-50%);
    background: rgba(0, 0, 0, 0.8);
    color: white;
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 12px;
    font-family: 'Poppins', sans-serif;
}

/* Download Button */
#downloadBtn {
    position: fixed;
    top: 20px;
    right: 20px;
    padding: 10px 20px;
    background: linear-gradient(135deg, #3b82f6, #8b5cf6);
    color: white;
    border: none;
    border-radius: 8px;
    cursor: pointer;
    font-family: 'Poppins', sans-serif;
    font-weight: 500;
    transition: all 0.2s;
}

#downloadBtn:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
}

/* Attribution Brand */
.brand {
    font-family: 'Poppins', sans-serif;
    font-size: 12px;
    font-weight: 600;
    color: #6b7280;
    background: #f3f4f6;
    padding: 4px 12px;
    border-radius: 4px;
}
```

### Responsive Design

```css
/* Mobile Adaptation */
@media (max-width: 1280px) {
    .slide-container {
        width: 100%;
        height: auto;
        aspect-ratio: 16/9;
    }
}

/* Hide navigation on small screens */
@media (max-width: 768px) {
    .nav-btn {
        display: none;
    }
}
```

---

## VII. Interaction Features

### Page Switching

```javascript
let currentSlide = 0;
const slides = document.querySelectorAll('.slide-container');
const totalSlides = slides.length;

function showSlide(index) {
    // Hide all slides
    slides.forEach(slide => {
        slide.classList.add('hidden');
    });

    // Show current slide
    slides[index].classList.remove('hidden');

    // Update indicator
    document.getElementById('pageIndicator').textContent = `${index + 1} / ${totalSlides}`;
}

function nextSlide() {
    currentSlide = (currentSlide + 1) % totalSlides;
    showSlide(currentSlide);
}

function prevSlide() {
    currentSlide = (currentSlide - 1 + totalSlides) % totalSlides;
    showSlide(currentSlide);
}
```

### Keyboard Navigation

```javascript
document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === ' ') {
        nextSlide();
    } else if (e.key === 'ArrowLeft') {
        prevSlide();
    } else if (e.key === 'Home') {
        currentSlide = 0;
        showSlide(currentSlide);
    } else if (e.key === 'End') {
        currentSlide = totalSlides - 1;
        showSlide(currentSlide);
    }
});
```

### Download Functionality

```javascript
function downloadCurrentSlide() {
    const element = slides[currentSlide];
    const filename = `slide_${currentSlide + 1}.png`;

    html2canvas(element, {
        scale: 2, // Higher resolution
        backgroundColor: '#ffffff'
    }).then(canvas => {
        const link = document.createElement('a');
        link.download = filename;
        link.href = canvas.toDataURL();
        link.click();
    });
}

// Attach to download button
document.getElementById('downloadBtn').addEventListener('click', downloadCurrentSlide);
```

### Hover Effects

```css
/* Card Hover Effect */
.glass-card {
    transition: all 0.3s ease;
}

.glass-card:hover {
    transform: translateY(-4px);
    box-shadow:
        0 4px 6px rgba(0, 0, 0, 0.1),
        0 8px 12px rgba(0, 0, 0, 0.08),
        0 16px 24px rgba(0, 0, 0, 0.06),
        0 24px 32px rgba(0, 0, 0, 0.04);
}

/* Button Hover Effect */
button {
    transition: all 0.2s ease;
}

button:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}
```

---

## VIII. Quality Checklist

### Before Generation
- [ ] Asked for attribution text
- [ ] Read and analyzed content source
- [ ] Planned page structure
- [ ] Selected appropriate color scheme

### During Generation
- [ ] Applied colored borders (2-4px)
- [ ] Used Grid layout instead of simple lists
- [ ] Included data visualization elements
- [ ] Used card-based design
- [ ] Added decorative elements
- [ ] Highlighted quotes with special styling
- [ ] Ensured font hierarchy
- [ ] Maintained ample white space

### After Generation
- [ ] Complete HTML structure
- [ ] All CDN resources included
- [ ] Keyboard navigation works
- [ ] Download functionality works
- [ ] Page indicator shows correctly
- [ ] Attribution on every slide
- [ ] File is self-contained

---

## IX. Design Philosophy Summary

**"Professionalism is not about stacking elements, but about making information both beautiful and understandable through careful layout, appropriate colors, clear hierarchy, and effective visualization. Every design decision serves content delivery, and every visual element has a reason to exist."**

参考优秀案例，持续迭代优化，创造令人印象深刻的演示文稿。

参考优秀案例，持续迭代优化，创造令人印象深刻的演示文稿。

## Version History

### v2.0 (2026-01-27)
- Complete redesign with Luminous Manuscript system
- Added color accent system
- Implemented glassmorphism cards
- Added multi-layer shadows
- Enhanced typography hierarchy
- Added interactive features (navigation, download)
- Improved page templates

### v1.0 (2026-01-12)
- Initial release
- Basic PPT generation
- Simple HTML structure
