@echo off
REM ========================================
REM Generated Skills Installation Script
REM ========================================
REM This script installs the 3 skills to ~/.claude/skills/

echo.
echo ========================================
echo Installing Generated Skills
echo ========================================
echo.

REM Check if target directory exists
if not exist "%USERPROFILE%\.claude\skills" (
    echo Creating skills directory...
    mkdir "%USERPROFILE%\.claude\skills"
)

REM Install each skill
echo.
echo Installing content-creator-x...
copy /Y "content-creator-x.md" "%USERPROFILE%\.claude\skills\content-creator-x.md"
if %ERRORLEVEL% EQU 0 (
    echo ✅ content-creator-x installed
) else (
    echo ❌ content-creator-x failed
)

echo.
echo Installing prompt-generator-nano...
copy /Y "prompt-generator-nano.md" "%USERPROFILE%\.claude\skills\prompt-generator-nano.md"
if %ERRORLEVEL% EQU 0 (
    echo ✅ prompt-generator-nano installed
) else (
    echo ❌ prompt-generator-nano failed
)

echo.
echo Installing social-engagement-x...
copy /Y "social-engagement-x.md" "%USERPROFILE%\.claude\skills\social-engagement-x.md"
if %ERRORLEVEL% EQU 0 (
    echo ✅ social-engagement-x installed
) else (
    echo ❌ social-engagement-x failed
)

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo To use the skills in Claude Code:
echo   /content-creator-x [your request]
echo   /prompt-generator-nano [your request]
echo   /social-engagement-x [your request]
echo.
echo Restart Claude Code if it's already running.
echo.
pause
