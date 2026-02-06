@echo off
chcp 65001 >nul
echo ========================================
echo    AI自媒体工作流快速启动
echo ========================================
echo.

echo [1] 检查Skill激活状态...
cd /d %USERPROFILE%\.claude\skills
dir /b | findstr /i "content-creator-x prompt-generator-nano social-engagement-x" >nul
if %errorlevel%==0 (
    echo [OK] 3个新Skill已激活
) else (
    echo [ERROR] Skill未激活，请运行: cp E:/AI/generated-skills/*.md ~/.claude/skills/
)

echo.
echo [2] 查看Skill列表...
echo    文件: E:\AI\generated-skills\README.md
echo.

echo [3] 查看工作流文档...
echo    文件: E:\AI\gemini-nano-banana-cc-workflow.md
echo.

echo [4] 查看使用示例...
echo    文件: E:\AI\skill-usage-examples.md
echo.

echo ========================================
echo    今日任务
echo ========================================
echo.
echo [任务1] 测试新Skill
echo   在Claude Code中输入:
echo   /content-creator-x "帮我创作一条关于'用AI破解拖延症'的内容"
echo.
echo [任务2] 设计本周内容
echo   在Claude Code中输入:
echo   /brainstorming "为@Soranlan设计本周5个内容创意"
echo.
echo [任务3] 生成转型宣言
echo   在Claude Code中输入:
echo   /content-creator-x "创作账号转型宣言"
echo.
echo ========================================
echo    按任意键打开文档...
echo ========================================
pause >nul

start notepad "E:\AI\generated-skills\README.md"
timeout /t 1 >nul
start notepad "E:\AI\gemini-nano-banana-cc-workflow.md"
timeout /t 1 >nul
start notepad "E:\AI\skill-usage-examples.md"

echo.
echo ========================================
echo    准备就绪！开始创作吧！
echo ========================================
echo.
echo 记住:
echo 1. 使用 /content-creator-x 创作内容
echo 2. 使用 /prompt-generator-nano 生成视觉
echo 3. 使用 /social-engagement-x 生成评论
echo.
pause
