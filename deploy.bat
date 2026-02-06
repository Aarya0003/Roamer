@echo off
echo ========================================
echo AI Trip Planning Agent - Deployment
echo ========================================
echo.

echo Step 1: Initialize Git Repository
git init
git add .
git commit -m "Initial commit - AI Trip Planning Agent"
git branch -M main

echo.
echo Step 2: Next Steps
echo ========================================
echo 1. Create a new repository on GitHub: https://github.com/new
echo 2. Copy the repository URL
echo 3. Run these commands:
echo.
echo    git remote add origin YOUR_GITHUB_REPO_URL
echo    git push -u origin main
echo.
echo 4. Go to https://share.streamlit.io/
echo 5. Sign in with GitHub
echo 6. Click "New app" and select your repository
echo 7. Add your API keys in "Advanced settings"
echo 8. Click "Deploy"
echo.
echo Your app will be live in 2-3 minutes!
echo ========================================
pause
