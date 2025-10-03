# 🚀 GitHub Deployment Guide

## Quick Deployment Instructions

### Option 1: Using GitHub Web Interface (Easiest)

1. **Go to your repository**: https://github.com/madhan-kumar-b/automatic-time-table-generate

2. **Upload files via web interface**:
   - Click "uploading an existing file" or drag and drop
   - Upload all files from your project folder
   - Commit with message: "Initial commit - Automatic Timetable Generator"

3. **Enable GitHub Pages**:
   - Go to Settings → Pages
   - Source: Deploy from a branch
   - Branch: main (or master)
   - Folder: / (root)
   - Click Save

4. **Your live site will be at**:
   ```
   https://madhan-kumar-b.github.io/automatic-time-table-generate/
   ```

### Option 2: Using Git Commands (If Git is installed)

```bash
# 1. Navigate to your project folder
cd "c:\Users\RAJARAJESHWARI\Desktop\ramya project"

# 2. Initialize git repository
git init

# 3. Add remote repository
git remote add origin https://github.com/madhan-kumar-b/automatic-time-table-generate.git

# 4. Add all files
git add .

# 5. Commit files
git commit -m "Initial commit - Automatic Timetable Generator"

# 6. Push to GitHub
git branch -M main
git push -u origin main
```

## 📁 Files Being Deployed

### Core Application Files
- `timetable_generator.py` - Main timetable generator
- `generate_individual_timetables.py` - HTML generator
- `view_timetables.py` - Local web server

### Generated Timetables
- `index.html` - Master overview page
- `session_A_timetable.html` - Session A timetable
- `session_B_timetable.html` - Session B timetable
- `session_C_timetable.html` - Session C timetable
- `timetables.json` - Raw data

### Documentation & Utilities
- `README.md` - Project documentation
- `PROJECT_SUMMARY.md` - Complete project summary
- `generate_timetables.bat` - Windows batch file
- `requirements.txt` - Python dependencies
- `.gitignore` - Git ignore rules

### GitHub Configuration
- `.github/workflows/deploy.yml` - Auto-deployment workflow
- `deploy.sh` - Deployment script

## 🌐 Live Demo Features

Once deployed to GitHub Pages, users can:

1. **View Master Overview** - Professional landing page with navigation
2. **Browse Individual Timetables** - Separate pages for each session
3. **Mobile-Friendly Display** - Responsive design works on all devices
4. **Print-Ready Format** - Clean printing layout for physical distribution

## 🔄 Auto-Deployment

The project includes GitHub Actions workflow that will:
- Automatically generate fresh timetables when code is pushed
- Deploy updated HTML files to GitHub Pages
- Keep the live site always current

## 📱 Access URLs (After Deployment)

- **Main Site**: https://madhan-kumar-b.github.io/automatic-time-table-generate/
- **Session A**: https://madhan-kumar-b.github.io/automatic-time-table-generate/session_A_timetable.html
- **Session B**: https://madhan-kumar-b.github.io/automatic-time-table-generate/session_B_timetable.html
- **Session C**: https://madhan-kumar-b.github.io/automatic-time-table-generate/session_C_timetable.html

## 🛠️ Local Development

To continue developing locally:

```bash
# Clone the repository
git clone https://github.com/madhan-kumar-b/automatic-time-table-generate.git

# Navigate to folder
cd automatic-time-table-generate

# Generate new timetables
python timetable_generator.py
python generate_individual_timetables.py

# View locally
python view_timetables.py
# Open: http://localhost:8000
```

## 📞 Support & Updates

- **Repository**: https://github.com/madhan-kumar-b/automatic-time-table-generate
- **Issues**: Report bugs or request features in GitHub Issues
- **Updates**: Push code changes to automatically update the live site

---

## 🎯 Next Steps After Deployment

1. **Test Live Site** - Verify all timetables display correctly
2. **Share URL** - Distribute the GitHub Pages URL to department staff
3. **Customize** - Modify courses/faculty and push updates
4. **Feedback** - Collect user feedback and implement improvements

🎉 **Ready for deployment to GitHub!**