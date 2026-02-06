@echo off
REM ========================================
REM Generated Skills Uninstallation Script
REM ========================================
REM This script removes the 3 skills from ~/.claude/skills/

echo.
echo ========================================
echo Uninstalling Generated Skills
echo ========================================
echo.

REM Check if target directory exists
if not exist "%USERPROFILE%\.claude\skills" (
    echo Skills directory not found. Nothing to uninstall.
    echo.
    pause
    exit /b 0
)

REM Uninstall each skill
set "skills=content-creator-x prompt-generator-nano social-engagement-x"
set "removed_count=0"

for %%s in (%skills%) do (
    echo.
    echo Uninstalling %%s...
    if exist "%USERPROFILE%\.claude\skills\%%s.md" (
        del /Q "%USERPROFILE%\.claude\skills\%%s.md"
        if %ERRORLEVEL% EQU 0 (
            echo ✅ %%s removed
            set /a "removed_count+=1"
        ) else (
            echo ❌ %%s removal failed
        )
    ) else (
        echo ⚠️  %%s not found (already removed?)
    )
)

echo.
echo ========================================
echo Uninstallation Complete!
echo ========================================
echo.
echo Removed %removed_count% skill(s).
echo.
echo To reinstall, run install-skills.bat
echo.
pause
