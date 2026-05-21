@echo off
echo ========================================
echo   Cricket Intelligence Platform
echo   Git Push Helper Script
echo ========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed or not in PATH
    echo Please install Git from: https://git-scm.com/
    pause
    exit /b 1
)

echo [1/7] Checking git status...
git status
echo.

echo [2/7] Adding all files to staging...
git add .
echo.

echo [3/7] Enter commit message (or press Enter for default):
set /p COMMIT_MSG="Commit message: "
if "%COMMIT_MSG%"=="" set COMMIT_MSG=feat: update Cricket Intelligence Platform

echo [4/7] Committing changes...
git commit -m "%COMMIT_MSG%"
echo.

echo [5/7] Checking remote repository...
git remote -v
echo.

REM Check if remote exists
git remote get-url origin >nul 2>&1
if errorlevel 1 (
    echo Remote 'origin' not found. Adding remote...
    git remote add origin https://github.com/SumitYadav63/APL-Data-Anlytics.git
    echo Remote added successfully!
    echo.
)

echo [6/7] Ensuring main branch...
git branch -M main
echo.

echo [7/7] Pushing to GitHub...
git push -u origin main
echo.

if errorlevel 1 (
    echo.
    echo ========================================
    echo   PUSH FAILED!
    echo ========================================
    echo.
    echo Possible solutions:
    echo 1. Check your internet connection
    echo 2. Verify GitHub credentials
    echo 3. Try: git pull origin main --allow-unrelated-histories
    echo 4. Then run this script again
    echo.
    echo For detailed help, see GIT_PUSH_GUIDE.md
    pause
    exit /b 1
) else (
    echo.
    echo ========================================
    echo   SUCCESS! Code pushed to GitHub
    echo ========================================
    echo.
    echo Repository: https://github.com/SumitYadav63/APL-Data-Anlytics
    echo.
    echo Next steps:
    echo 1. Visit your repository on GitHub
    echo 2. Verify all files are present
    echo 3. Check that README displays correctly
    echo 4. Add repository description and topics
    echo.
)

pause
