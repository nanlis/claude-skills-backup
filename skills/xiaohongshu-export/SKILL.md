---
name: xiaohongshu-export
description: Export Xiaohongshu note data to Excel format. Includes data extraction, processing, and Excel file generation for Xiaohongshu social media analysis. Use when analyzing Xiaohongshu content performance or building data reports.
license: MIT
metadata:
  version: 1.0.0
  author: Xiaohongshu Export Tools
  category: data-export
  domain: xiaohongshu-analysis
  updated: 2026-01-27
  python-tools: xiaohongshu_notes_export.py
  output-format: Excel (.xlsx)
---

# Xiaohongshu Export

Export Xiaohongshu note data to Excel format for analysis and reporting.

## Keywords

Xiaohongshu, data export, Excel, social media analysis, note data, content performance, 小红书, 笔记导出, 数据分析

## Quick Start

### Basic Usage
```bash
python xiaohongshu_notes_export.py
```

Exports Xiaohongshu note data to Excel file on desktop.

### With Custom Data
```python
from xiaohongshu_export import export_notes

notes = [
    {
        "标题": "小眼睛卡死200别硬更！我来告诉你为什么！",
        "作者": "元气锦宝",
        "发布时间": "2026-01-24",
        "点赞数": 1572,
        "作者粉丝数": 230,
        "笔记链接": "https://www.xiaohongshu.com/explore/..."
    }
]

export_notes(notes, "custom_export.xlsx")
```

## Core Capabilities

### 1. Data Export (xiaohongshu_notes_export.py)

**Purpose:** Export Xiaohongshu note data to Excel format.

**Input Data Structure:**
```python
notes_data = [
    {
        "标题": "笔记标题",
        "作者": "作者昵称",
        "发布时间": "2026-01-24",
        "点赞数": 1572,
        "作者粉丝数": 230,
        "笔记链接": "https://www.xiaohongshu.com/explore/..."
    },
    ...
]
```

**Output:**
- Excel file (.xlsx) with timestamp
- Location: Desktop
- Filename: `小红书_爆款笔记数据_YYYYMMDD_HHMMSS.xlsx`

**Excel Columns:**
| Column | Description |
|--------|-------------|
| 标题 | Note title |
| 作者 | Author name |
| 发布时间 | Publication date |
| 点赞数 | Like count |
| 作者粉丝数 | Author follower count |
| 笔记链接 | Note URL |

### 2. Data Processing

**Features:**
- Timestamp generation
- File path construction
- Data validation
- Progress reporting

**Process Flow:**
```
1. Prepare notes data
   ↓
2. Generate timestamp
   ↓
3. Build file path (Desktop)
   ↓
4. Create Excel file
   ↓
5. Write headers and data
   ↓
6. Output file location
```

### 3. Data Analysis

**Features:**
- Data overview display
- Summary statistics
- Progress tracking

**Output Information:**
- Total number of notes
- Individual note details
- File save location
- Data structure confirmation

## Technical Requirements

### Dependencies
```bash
# Python standard library (no external packages required)
# ExcelTool or openpyxl for Excel file creation
```

### File Structure
```
E:\AI\skills\xiaohongshu-export\
├── SKILL.md
├── scripts/
│   ├── __init__.py
│   ├── quick_validate.py
│   └── xiaohongshu_notes_export.py
└── references/
    └── data_format.md
```

## Usage Examples

### Example 1: Basic Export
```bash
python xiaohongshu_notes_export.py
```

**Output:**
```
正在创建Excel文件...
文件路径：C:\Users\用户名\Desktop\小红书_爆款笔记数据_20260127_143022.xlsx
共 2 条笔记数据

数据概览：
1. 小眼睛卡死200别硬更！我来告诉你为什么！
   作者：元气锦宝 (粉丝数：230)
   点赞数：1572
   发布时间：2026-01-24
   链接：https://www.xiaohongshu.com/explore/...

✅ 数据准备完成！
📁 Excel文件将保存到：C:\Users\用户名\Desktop\小红书_爆款笔记数据_20260127_143022.xlsx

=== Excel文件信息 ===
文件路径: C:\Users\用户名\Desktop\小红书_爆款笔记数据_20260127_143022.xlsx
表头: ['标题', '作者', '发布时间', '点赞数', '作者粉丝数', '笔记链接']
数据行数: 2
```

### Example 2: With Custom Data
```python
from xiaohongshu_export import export_notes
from datetime import datetime

# Prepare data
notes = [
    {
        "标题": "爆款笔记标题1",
        "作者": "作者A",
        "发布时间": "2026-01-24",
        "点赞数": 1000,
        "作者粉丝数": 5000,
        "笔记链接": "https://www.xiaohongshu.com/explore/..."
    },
    {
        "标题": "爆款笔记标题2",
        "作者": "作者B",
        "发布时间": "2026-01-25",
        "点赞数": 2000,
        "作者粉丝数": 10000,
        "笔记链接": "https://www.xiaohongshu.com/explore/..."
    }
]

# Export
export_notes(notes, "my_export.xlsx")
```

### Example 3: Data Analysis
```python
# Analyze exported data
import pandas as pd

# Read Excel file
df = pd.read_excel("小红书_爆款笔记数据_20260127_143022.xlsx")

# Basic statistics
print(f"总笔记数: {len(df)}")
print(f"平均点赞数: {df['点赞数'].mean():.0f}")
print(f"最高点赞数: {df['点赞数'].max()}")
print(f"平均粉丝数: {df['作者粉丝数'].mean():.0f}")

# Top performers
top_notes = df.nlargest(5, '点赞数')
print("\n点赞数最高的5条笔记:")
for idx, row in top_notes.iterrows():
    print(f"{row['标题']} - {row['点赞数']}赞")
```

## Data Format

### Input Data Structure

#### Required Fields
| Field | Type | Description |
|-------|------|-------------|
| 标题 | String | Note title |
| 作者 | String | Author name |
| 发布时间 | String | Publication date (YYYY-MM-DD) |
| 点赞数 | Integer | Like count |
| 作者粉丝数 | Integer | Author follower count |
| 笔记链接 | String | Note URL |

#### Example Input
```python
notes_data = [
    {
        "标题": "小眼睛卡死200别硬更！我来告诉你为什么！",
        "作者": "元气锦宝",
        "发布时间": "2026-01-24",
        "点赞数": 1572,
        "作者粉丝数": 230,
        "笔记链接": "https://www.xiaohongshu.com/explore/69528bc00000000022030509"
    },
    {
        "标题": "因为爱看bilibili我的选品水平已经无人能敌",
        "作者": "动物园园长",
        "发布时间": "2026-01-24",
        "点赞数": 1201,
        "作者粉丝数": 8946,
        "笔记链接": "https://www.xiaohongshu.com/explore/692e3cf8000000001e026ed2"
    }
]
```

### Output Excel Format

#### Excel Structure
```
| 标题 | 作者 | 发布时间 | 点赞数 | 作者粉丝数 | 笔记链接 |
|------|------|----------|--------|------------|----------|
| 标题1 | 作者A | 2026-01-24 | 1572 | 230 | https://... |
| 标题2 | 作者B | 2026-01-24 | 1201 | 8946 | https://... |
```

#### File Naming Convention
```
小红书_爆款笔记数据_YYYYMMDD_HHMMSS.xlsx

Example:
小红书_爆款笔记数据_20260127_143022.xlsx
```

## Analysis Capabilities

### 1. Content Performance Analysis

**Metrics:**
- Like count (点赞数)
- Engagement rate (likes per follower)
- Content popularity

**Analysis Examples:**
```python
# Calculate engagement rate
df['engagement_rate'] = df['点赞数'] / df['作者粉丝数']

# Find high-engagement content
high_engagement = df[df['engagement_rate'] > 0.1]
```

### 2. Author Analysis

**Metrics:**
- Follower count (作者粉丝数)
- Content output
- Average performance

**Analysis Examples:**
```python
# Group by author
author_stats = df.groupby('作者').agg({
    '点赞数': ['count', 'mean', 'max'],
    '作者粉丝数': 'first'
})
```

### 3. Temporal Analysis

**Metrics:**
- Publication date
- Trend analysis
- Seasonal patterns

**Analysis Examples:**
```python
# Convert date
df['发布时间'] = pd.to_datetime(df['发布时间'])

# Monthly analysis
monthly_stats = df.groupby(df['发布时间'].dt.to_period('M')).agg({
    '点赞数': ['count', 'mean', 'sum']
})
```

### 4. Content Type Analysis

**Metrics:**
- Title keywords
- Content themes
- Performance by theme

**Analysis Examples:**
```python
# Keyword extraction
keywords = ['教程', '技巧', '推荐', '分享', '避坑']

for keyword in keywords:
    df[f'has_{keyword}'] = df['标题'].str.contains(keyword)

# Performance by keyword
for keyword in keywords:
    avg_likes = df[df[f'has_{keyword}']]['点赞数'].mean()
    print(f"{keyword}: {avg_likes:.0f}赞")
```

## Common Use Cases

### Use Case 1: Competitor Analysis
```python
# Analyze competitor content
competitor_notes = [
    {"标题": "竞品1标题", "作者": "竞品A", "点赞数": 5000, ...},
    {"标题": "竞品2标题", "作者": "竞品B", "点赞数": 3000, ...}
]

export_notes(competitor_notes, "competitor_analysis.xlsx")

# Analyze
df = pd.read_excel("competitor_analysis.xlsx")
print(f"竞品平均点赞数: {df['点赞数'].mean():.0f}")
print(f"竞品最高点赞数: {df['点赞数'].max()}")
```

### Use Case 2: Content Strategy
```python
# Analyze your own content
my_notes = [
    {"标题": "我的笔记1", "点赞数": 1000, ...},
    {"标题": "我的笔记2", "点赞数": 1500, ...}
]

export_notes(my_notes, "my_content.xlsx")

# Find patterns
df = pd.read_excel("my_content.xlsx")
top_performers = df.nlargest(3, '点赞数')

print("表现最好的笔记:")
for idx, row in top_performers.iterrows():
    print(f"- {row['标题']} ({row['点赞数']}赞)")
```

### Use Case 3: Performance Tracking
```python
# Track performance over time
weekly_notes = [
    {"标题": "周1笔记", "发布时间": "2026-01-01", "点赞数": 800, ...},
    {"标题": "周2笔记", "发布时间": "2026-01-08", "点赞数": 1200, ...},
    {"标题": "周3笔记", "发布时间": "2026-01-15", "点赞数": 1500, ...}
]

export_notes(weekly_notes, "weekly_performance.xlsx")

# Analyze trends
df = pd.read_excel("weekly_performance.xlsx")
df['发布时间'] = pd.to_datetime(df['发布时间'])
df = df.sort_values('发布时间')

print("点赞数趋势:")
for idx, row in df.iterrows():
    print(f"{row['发布时间'].date()}: {row['点赞数']}赞")
```

## Best Practices

### 1. Data Collection
- **Consistent format** - Use same fields for all notes
- **Accurate data** - Verify numbers before export
- **Complete records** - Include all relevant fields
- **Regular updates** - Export data periodically

### 2. Data Quality
- **Validate fields** - Ensure all required fields present
- **Check data types** - Numbers should be integers
- **Verify URLs** - Ensure links are valid
- **Standardize dates** - Use YYYY-MM-DD format

### 3. Analysis Approach
- **Start simple** - Basic statistics first
- **Look for patterns** - What content performs well?
- **Compare** - Your content vs competitors
- **Iterate** - Use insights to improve

### 4. File Management
- **Organize exports** - Keep files in dated folders
- **Version control** - Use timestamps in filenames
- **Backup** - Save important data
- **Archive** - Keep historical records

## Integration with Other Skills

### Combined Workflow

#### 1. Xiaohongshu Export + Data Analysis
```bash
# Export data
python xiaohongshu_notes_export.py

# Analyze with pandas
python -c "import pandas as pd; df = pd.read_excel('小红书_爆款笔记数据_*.xlsx'); print(df.describe())"
```

#### 2. Xiaohongshu Export + PPT Generator
```bash
# Export data
python xiaohongshu_notes_export.py

# Create PPT from analysis
/ppt-generator 把 xiaohongshu_analysis.md 做成 PPT
```

#### 3. Xiaohongshu Export + Agent Skills
```python
# Export data
from xiaohongshu_export import export_notes

# Analyze with agent skills
from agent_skills import AgentRegistry
registry = AgentRegistry()

# Generate insights
result = registry.execute_skill("知识转化", {
    "raw_content": "小红书数据分析报告...",
    "target_format": "口语化"
})
```

## Troubleshooting

### Q1: Excel File Not Created
**Error:** ModuleNotFoundError for ExcelTool

**Solution:** Install required package:
```bash
pip install openpyxl
```

### Q2: File Path Issues
**Error:** Permission denied or path not found

**Solution:** Check desktop path:
```python
import os
desktop = os.path.join(os.path.expanduser("~"), "Desktop")
print(f"Desktop path: {desktop}")
```

### Q3: Data Format Errors
**Error:** KeyError for missing fields

**Solution:** Ensure all required fields present:
```python
required_fields = ["标题", "作者", "发布时间", "点赞数", "作者粉丝数", "笔记链接"]
for note in notes_data:
    for field in required_fields:
        if field not in note:
            print(f"Missing field: {field}")
```

### Q4: Encoding Issues
**Error:** UnicodeDecodeError

**Solution:** Use UTF-8 encoding:
```python
# For reading/writing files
with open('file.txt', 'r', encoding='utf-8') as f:
    content = f.read()
```

## Advanced Usage

### 1. Batch Export
```python
from xiaohongshu_export import export_notes
import pandas as pd

# Multiple datasets
datasets = {
    "competitor": [...],
    "my_content": [...],
    "trending": [...]
}

for name, data in datasets.items():
    export_notes(data, f"{name}_export.xlsx")
```

### 2. Data Validation
```python
def validate_notes(notes_data):
    """Validate note data before export"""
    required_fields = ["标题", "作者", "发布时间", "点赞数", "作者粉丝数", "笔记链接"]

    for i, note in enumerate(notes_data):
        for field in required_fields:
            if field not in note:
                raise ValueError(f"Note {i+1} missing field: {field}")

        # Validate data types
        if not isinstance(note["点赞数"], int):
            raise ValueError(f"Note {i+1} 点赞数 must be integer")

        if not isinstance(note["作者粉丝数"], int):
            raise ValueError(f"Note {i+1} 作者粉丝数 must be integer")

    return True
```

### 3. Custom Export Function
```python
import pandas as pd
from datetime import datetime
import os

def custom_export(notes_data, filename=None, output_dir=None):
    """Custom export with additional options"""

    # Generate filename if not provided
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"xiaohongshu_export_{timestamp}.xlsx"

    # Determine output directory
    if output_dir is None:
        output_dir = os.path.join(os.path.expanduser("~"), "Desktop")

    # Create full path
    filepath = os.path.join(output_dir, filename)

    # Create DataFrame
    df = pd.DataFrame(notes_data)

    # Save to Excel
    df.to_excel(filepath, index=False)

    print(f"✅ Exported {len(notes_data)} notes to {filepath}")
    return filepath
```

## References

- `references/data_format.md` - Data format specifications
- `references/analysis_examples.md` - Analysis examples and templates

## Version History

### 1.0.0 (2026-01-27)
- Initial documentation
- Complete export functionality
- Data format specifications
- Analysis examples
