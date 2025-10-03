@echo off
echo.
echo ============================================
echo GitHub Deployment Preparation Complete!
echo ============================================
echo.
echo Your project is ready for GitHub deployment.
echo.
echo DEPLOYMENT OPTIONS:
echo.
echo Option 1: GitHub Web Interface (RECOMMENDED)
echo -------------------------------------------
echo 1. Go to: https://github.com/madhan-kumar-b/automatic-time-table-generate
echo 2. Click "uploading an existing file" 
echo 3. Drag and drop ALL files from this folder
echo 4. Commit with message: "Automatic Timetable Generator"
echo 5. Go to Settings ^> Pages ^> Source: main branch
echo 6. Your site will be live at:
echo    https://madhan-kumar-b.github.io/automatic-time-table-generate/
echo.
echo Option 2: Install Git and use commands
echo --------------------------------------
echo 1. Install Git from: https://git-scm.com/download/windows
echo 2. Run: git init
echo 3. Run: git remote add origin https://github.com/madhan-kumar-b/automatic-time-table-generate.git
echo 4. Run: git add .
echo 5. Run: git commit -m "Initial commit"
echo 6. Run: git push -u origin main
echo.
echo FILES READY FOR DEPLOYMENT:
echo ---------------------------
dir /b
echo.
echo Read DEPLOYMENT_GUIDE.md for detailed instructions.
echo.
pause