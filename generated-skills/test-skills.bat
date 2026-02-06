@echo off
REM ========================================
REM Generated Skills Test Script
REM ========================================
REM This script tests if skills are properly installed

echo.
echo ========================================
echo Testing Generated Skills
echo ========================================
echo.

REM Check if target directory exists
if not exist "%USERPROFILE%\.claude\skills" (
    echo ❌ Skills directory not found!
    echo    Please run install-skills.bat first.
    echo.
    pause
    exit /b 1
)

REM Test each skill
set "skills=content-creator-x prompt-generator-nano social-engagement-x"
set "all_passed=true"

for %%s in (%skills%) do (
    echo.
    echo Testing %%s...
    if exist "%USERPROFILE%\.claude\skills\%%s.md" (
        echo ✅ %%s found in skills directory

        REM Check file size (should be > 0 bytes)
        for %%F in ("%USERPROFILE%\.claude\skills\%%s.md") do (
            set "file_size=%%~zF"
            if !file_size! GTR 0 (
                echo ✅ %%s file size: !file_size! bytes
            ) else (
                echo ❌ %%s file is empty
                set "all_passed=false"
            )
        )
    ) else (
        echo ❌ %%s NOT found in skills directory
        set "all_passed=false"
    )
)

echo.
echo ========================================
echo Test Results
echo ========================================
echo.

if "%all_passed%"=="true" (
    echo ✅ All skills are properly installed!
    echo.
    echo Next steps:
    echo 1. Restart Claude Code
    echo 2. Try these commands:
    echo.
    echo    /content-creator-x 帮我创作一条关于AI工具的内容
    echo    /prompt-generator-nano 生成一张科技感海报的提示词
    echo    /social-engagement-x 为这条推文生成5条评论
    echo.
) else (
    echo ❌ Some skills failed the test.
    echo    Please run install-skills.bat again.
    echo.
)

pause
