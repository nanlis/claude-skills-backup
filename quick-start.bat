@echo off
chcp 65001 >nul
echo ========================================
echo    AI自媒体工作流快速启动器
echo ========================================
echo.

echo [1/5] 检查Skill激活状态...
cd /d %USERPROFILE%\.claude\skills
dir /b | findstr /i "content-creator-x" >nul
if %errorlevel%==0 (
    echo [OK] content-creator-x 已激活
) else (
    echo [ERROR] content-creator-x 未激活
)

dir /b | findstr /i "prompt-generator-nano" >nul
if %errorlevel%==0 (
    echo [OK] prompt-generator-nano 已激活
) else (
    echo [ERROR] prompt-generator-nano 未激活
)

dir /b | findstr /i "social-engagement-x" >nul
if %errorlevel%==0 (
    echo [OK] social-engagement-x 已激活
) else (
    echo [ERROR] social-engagement-x 未激活
)

echo.
echo [2/5] 查看现有Skills...
cd /d %USERPROFILE%\.claude\skills
dir /b | findstr /i "brainstorming writing-plans canvas-design x-article-publisher systematic-debugging dispatching-parallel-agents prompt-generator verification-before-completion" >nul
if %errorlevel%==0 (
    echo [OK] 核心Skills已存在
) else (
    echo [WARNING] 部分核心Skills缺失
)

echo.
echo [3/5] 检查工作流文档...
if exist "E:\AI\gemini-nano-banana-cc-workflow.md" (
    echo [OK] 工作流文档存在
) else (
    echo [ERROR] 工作流文档不存在
)

echo.
echo [4/5] 检查Skill文档...
if exist "E:\AI\generated-skills\README.md" (
    echo [OK] Skill文档存在
) else (
    echo [ERROR] Skill文档不存在
)

echo.
echo [5/5] 生成今日任务清单...
echo.
echo ========================================
echo    今日任务清单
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
echo [任务4] 激活完整工作流
echo   阅读: E:\AI\gemini-nano-banana-cc-workflow.md
echo.
echo ========================================
echo    快速链接
echo ========================================
echo.
echo [1] 查看Skill列表
echo    notepad "E:\AI\generated-skills\README.md"
echo.
echo [2] 查看工作流文档
echo    notepad "E:\AI\gemini-nano-banana-cc-workflow.md"
echo.
echo [3] 查看Notion文档
echo    explorer "E:\资源库\notion documents\私人与共享"
echo.
echo [4] 查看Claude Skills
echo    explorer "%USERPROFILE%\.claude\skills"
echo.
echo ========================================
echo    按任意键打开文档...
echo ========================================
pause >nul

echo.
echo 正在打开文档...
start notepad "E:\AI\generated-skills\README.md"
timeout /t 2 >nul
start notepad "E:\AI\gemini-nano-banana-cc-workflow.md"

echo.
echo ========================================
echo    准备就绪！开始创作吧！
echo ========================================
echo.
echo 记住:
echo 1. 使用 /content-creator-x 创作内容
echo 2. 使用 /prompt-generator-nano 生成视觉
echo 3. 使用 /social-engagement-x 生成评论
echo 4. 阅读工作流文档了解完整流程
echo.
pause
