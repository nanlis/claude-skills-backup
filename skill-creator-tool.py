#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Skill创建工具
基于Notion文档自动生成Claude Skill
"""

import json
import os
import sys
from pathlib import Path

# 设置控制台编码为UTF-8
if sys.platform == 'win32':
    import ctypes
    ctypes.windll.kernel32.SetConsoleOutputCP(65001)
    ctypes.windll.kernel32.SetConsoleCP(65001)

class SkillCreator:
    def __init__(self, base_path="E:/资源库/notion documents/私人与共享"):
        self.base_path = Path(base_path)
        self.skills_output = Path("E:/AI/generated-skills")
        self.skills_output.mkdir(exist_ok=True)

    def create_content_creator_x(self):
        """创建 content-creator-x Skill"""
        skill = {
            "name": "content-creator-x",
            "description": "专精于X平台内容创作，从定位到爆款的完整体系。使用时自动应用自媒体内容创作公理体系",
            "license": "MIT",
            "skills": [
                {
                    "name": "定位层",
                    "description": "赛道选择 + 差异化定位",
                    "triggers": ["定位", "赛道", "差异化", "个人品牌"],
                    "steps": [
                        "分析三个开放式问题：100年后还会存在的需求、粉丝真正想要的、如何胜出",
                        "设计差异化定位表：内容风格、表达方式、互动距离、价值交付",
                        "建立个人品牌三要素：名字/ID、头像/视觉、备注/简介"
                    ]
                },
                {
                    "name": "利他层",
                    "description": "价值设计 + 粉丝需求分析",
                    "triggers": ["利他", "价值", "粉丝需求"],
                    "steps": [
                        "回答利他三问：粉丝想要什么？怎么给？如何超越期待？",
                        "选择价值类型：知识价值、情绪价值、实用价值、认同价值",
                        "每条内容发布前检查利他性"
                    ]
                },
                {
                    "name": "内容层",
                    "description": "钩子设计 + 情绪轨道 + 内容结构",
                    "triggers": ["内容", "钩子", "情绪", "结构"],
                    "steps": [
                        "选择钩子类型：极端发现/踩坑、反常识结论、结果前置",
                        "设计情绪轨道：屈辱感、代价感、反噬感、荒诞感、温柔残酷",
                        "构建内容结构：钩子(10%) → 痛点(60%) → 洞见(20%) → 互动(10%)"
                    ]
                },
                {
                    "name": "传播层",
                    "description": "草船借箭 + 秒回评论 + 大V转帖",
                    "triggers": ["传播", "草船借箭", "评论", "转帖"],
                    "steps": [
                        "草船借箭：Quote大V、高质量评论、参与热门话题",
                        "秒回评论：发布后30分钟内回复所有评论",
                        "求大V转帖：私信请求转发，说明对粉丝的价值"
                    ]
                },
                {
                    "name": "迭代层",
                    "description": "数据诊断 + 持续优化",
                    "triggers": ["迭代", "数据", "优化", "复盘"],
                    "steps": [
                        "24小时数据诊断：曝光、点赞、评论、转发、收藏",
                        "找出Top 3影响因素：钩子类型？情绪赛道？发布时间？",
                        "下一批内容只调这3个变量，其他保持不变"
                    ]
                }
            ],
            "output_format": "Markdown格式，包含完整的内容框架和可执行步骤",
            "quality_check": [
                "是否使用了三种钩子之一？",
                "是否聚焦在1-2个最痛的点？",
                "是否有可截图传播的金句？",
                "结尾是否是问题式？",
                "是否利他？粉丝能得到什么？"
            ]
        }

        # 保存Skill文件
        skill_path = self.skills_output / "content-creator-x.md"
        with open(skill_path, 'w', encoding='utf-8') as f:
            f.write(f"""# {skill['name']}

{skill['description']}

## 许可证
{skill['license']}

## 核心能力

""")

            for i, s in enumerate(skill['skills'], 1):
                f.write(f"### {i}. {s['name']}\n\n")
                f.write(f"**描述**: {s['description']}\n\n")
                f.write(f"**触发词**: {', '.join(s['triggers'])}\n\n")
                f.write(f"**执行步骤**:\n")
                for step in s['steps']:
                    f.write(f"- {step}\n")
                f.write("\n")

        print(f"[OK] Created: {skill_path}")
        return skill

    def create_prompt_generator_nano(self):
        """创建 prompt-generator-nano Skill"""
        skill = {
            "name": "prompt-generator-nano",
            "description": "专精于Nano Banana Pro的提示词生成，五段式结构 + 六轴画面描述",
            "license": "MIT",
            "skills": [
                {
                    "name": "五段式结构",
                    "description": "任务宣言 + 画面描述 + 参考素材 + 输出要求 + 负面约束",
                    "triggers": ["提示词", "nano", "banana", "生图"],
                    "steps": [
                        "① 任务宣言：生成类型 + 用途 + 风格 + 构图参考",
                        "② 画面描述：六轴完整描述（主体/动作/环境/构图/光线/风格）",
                        "③ 参考素材：指定图像参考和一致性要求",
                        "④ 输出要求：生成数量 + 分辨率 + 画幅比例",
                        "⑤ 负面约束：避免的错误和问题"
                    ]
                },
                {
                    "name": "六轴画面描述",
                    "description": "主体/动作/环境/构图/光线/风格",
                    "triggers": ["六轴", "画面", "描述"],
                    "steps": [
                        "主体：年龄/性别/外形/气质，皮肤瑕疵，骨骼用力感",
                        "动作：在干嘛？表情？互动对象？",
                        "环境：室内/室外？背景关键元素？",
                        "构图：景别/机位/画幅比例",
                        "光线：主光/辅光/色温/时间",
                        "风格：真实照片/插画？氛围？"
                    ]
                },
                {
                    "name": "物理自洽",
                    "description": "材质 + 光学逻辑 + 相机感",
                    "triggers": ["物理", "材质", "光学", "相机"],
                    "steps": [
                        "材质：皮肤湿度、头发湿发感、石材颗粒、瓷砖拼缝",
                        "光学逻辑：主光+辅光+色温关系，拒绝HDR",
                        "相机感：焦段/光圈/景深/噪点"
                    ]
                },
                {
                    "name": "真实感增强",
                    "description": "皮肤细节 + 毛孔 + 瑕疵",
                    "triggers": ["真实感", "皮肤", "毛孔", "瑕疵"],
                    "steps": [
                        "加入皮肤细节：毛孔颜色深且清晰可见，细纹和皱纹",
                        "加入自然瑕疵：细小的桃绒，天然瑕疵",
                        "加入干燥感：嘴唇和鼻子有轻微干燥感"
                    ]
                }
            ],
            "output_format": "完整的Nano Banana提示词，包含五段式结构",
            "quality_check": [
                "是否使用自然语言描述场景？",
                "六轴是否完整？",
                "是否有负面约束？",
                "是否避免关键词堆砌？"
            ]
        }

        # 保存Skill文件
        skill_path = self.skills_output / "prompt-generator-nano.md"
        with open(skill_path, 'w', encoding='utf-8') as f:
            f.write(f"""# {skill['name']}

{skill['description']}

## 许可证
{skill['license']}

## 核心能力

""")

            for i, s in enumerate(skill['skills'], 1):
                f.write(f"### {i}. {s['name']}\n\n")
                f.write(f"**描述**: {s['description']}\n\n")
                f.write(f"**触发词**: {', '.join(s['triggers'])}\n\n")
                f.write(f"**执行步骤**:\n")
                for step in s['steps']:
                    f.write(f"- {step}\n")
                f.write("\n")

        print(f"[OK] Created: {skill_path}")
        return skill

    def create_social_engagement_x(self):
        """创建 social-engagement-x Skill"""
        skill = {
            "name": "social-engagement-x",
            "description": "专精于X平台高质量评论生成，STEPPS模型 + 评论类型配比",
            "license": "MIT",
            "skills": [
                {
                    "name": "STEPPS模型",
                    "description": "社交货币 + 触发器 + 情绪 + 公开性 + 实用价值 + 故事",
                    "triggers": ["评论", "互动", "STEPPS"],
                    "steps": [
                        "社交货币：让分享者显得聪明/有品味/消息灵通",
                        "触发器：绑定高频场景，容易被想起",
                        "情绪：高唤醒情绪（愤怒/兴奋/敬畏/幽默）",
                        "公开性：容易被看见/模仿的行为",
                        "实用价值：对别人有直接帮助",
                        "故事：有具体案例/个人经历"
                    ]
                },
                {
                    "name": "评论类型配比",
                    "description": "5条评论角度各异",
                    "triggers": ["评论类型", "配比"],
                    "steps": [
                        "接梗款(1条)：幽默回应原帖，快速拉近距离",
                        "经验款(1-2条)：分享类似经历，社交货币+故事",
                        "实用款(1条)：给出具体技巧/信息",
                        "争议款(0-1条)：抛出不同观点，引发讨论",
                        "互动款(0-1条)：提问/求助，引导回复"
                    ]
                },
                {
                    "name": "审查标准",
                    "description": "确保评论质量",
                    "triggers": ["审查", "质量"],
                    "steps": [
                        "像真实用户吗？（不像营销号/AI）",
                        "STEPPS命中几个维度？",
                        "长度合适吗？（15-50字）",
                        "情绪唤醒度高吗？",
                        "有互动/转发动力吗？"
                    ]
                }
            ],
            "output_format": "5条评论，每条15-50字，角度各异",
            "quality_check": [
                "是否像真实用户？",
                "是否命中2个以上STEPPS维度？",
                "长度是否合适？",
                "情绪唤醒度是否高？"
            ]
        }

        # 保存Skill文件
        skill_path = self.skills_output / "social-engagement-x.md"
        with open(skill_path, 'w', encoding='utf-8') as f:
            f.write(f"""# {skill['name']}

{skill['description']}

## 许可证
{skill['license']}

## 核心能力

""")

            for i, s in enumerate(skill['skills'], 1):
                f.write(f"### {i}. {s['name']}\n\n")
                f.write(f"**描述**: {s['description']}\n\n")
                f.write(f"**触发词**: {', '.join(s['triggers'])}\n\n")
                f.write(f"**执行步骤**:\n")
                for step in s['steps']:
                    f.write(f"- {step}\n")
                f.write("\n")

        print(f"[OK] Created: {skill_path}")
        return skill

    def create_all_skills(self):
        """创建所有Skill"""
        print("[START] Creating Skills...")

        skills = [
            self.create_content_creator_x(),
            self.create_prompt_generator_nano(),
            self.create_social_engagement_x()
        ]

        # 创建Skill索引
        self.create_skill_index(skills)

        print(f"\n[DONE] Created {len(skills)} Skills")
        print(f"[PATH] Saved to: {self.skills_output}")

    def create_skill_index(self, skills):
        """创建Skill索引文件"""
        index_path = self.skills_output / "README.md"

        with open(index_path, 'w', encoding='utf-8') as f:
            f.write("# 你的专属Skill库\n\n")
            f.write("基于Notion文档重构的Claude Skills\n\n")
            f.write("## Skill列表\n\n")

            for i, skill in enumerate(skills, 1):
                f.write(f"### {i}. {skill['name']}\n\n")
                f.write(f"**描述**: {skill['description']}\n\n")
                f.write(f"**核心能力**:\n")
                for s in skill['skills']:
                    f.write(f"- {s['name']}: {s['description']}\n")
                f.write("\n")
                f.write(f"**触发词**: {', '.join(skill['skills'][0]['triggers'])}\n\n")
                f.write(f"**输出格式**: {skill['output_format']}\n\n")
                f.write("---\n\n")

            f.write("## 使用方法\n\n")
            f.write("### 1. 激活Skill\n")
            f.write("```bash\n")
            f.write("# 将Skill文件复制到 ~/.claude/skills/\n")
            f.write("cp *.md ~/.claude/skills/\n")
            f.write("```\n\n")

            f.write("### 2. 在Claude Code中使用\n")
            f.write("```bash\n")
            f.write("# 创作X内容\n")
            f.write("/content-creator-x 帮我创作一条关于AI工具的内容\n")
            f.write("\n")
            f.write("# 生成Nano Banana提示词\n")
            f.write("/prompt-generator-nano 生成一张科技感海报的提示词\n")
            f.write("\n")
            f.write("# 生成高质量评论\n")
            f.write("/social-engagement-x 为这条推文生成5条评论\n")
            f.write("```\n\n")

            f.write("### 3. 集成到工作流\n")
            f.write("```bash\n")
            f.write("# 使用 dispatching-parallel-agents 并行处理\n")
            f.write("/dispatching-parallel-agents 同时创作内容和生成视觉\n")
            f.write("```\n\n")

            f.write("## 技能组合建议\n\n")
            f.write("### 内容创作流程\n")
            f.write("1. **创意生成**: brainstorming\n")
            f.write("2. **内容创作**: content-creator-x\n")
            f.write("3. **视觉设计**: prompt-generator-nano\n")
            f.write("4. **互动运营**: social-engagement-x\n")
            f.write("5. **数据分析**: systematic-debugging\n\n")

            f.write("### 变现产品流程\n")
            f.write("1. **产品设计**: prompt-generator (创建Prompt模板)\n")
            f.write("2. **课程设计**: writing-plans (制定课程计划)\n")
            f.write("3. **视觉设计**: canvas-design (设计课程封面)\n")
            f.write("4. **销售文案**: content-creator-x (创作销售内容)\n\n")

        print(f"[OK] Index created: {index_path}")

# 运行工具
if __name__ == "__main__":
    creator = SkillCreator()
    creator.create_all_skills()
