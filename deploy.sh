#!/bin/bash

# Deploy script for GitHub Pages
echo "🚀 Deploying Automatic Timetable Generator to GitHub..."

# Generate fresh timetables
echo "📅 Generating new timetables..."
python3 timetable_generator.py
python3 generate_individual_timetables.py

echo "✅ Timetables generated successfully!"
echo "🌐 Ready for GitHub Pages deployment"

# Files that will be deployed:
echo ""
echo "📄 Files to be deployed:"
echo "  - index.html (Master Overview)"
echo "  - session_A_timetable.html"
echo "  - session_B_timetable.html" 
echo "  - session_C_timetable.html"
echo "  - README.md"
echo "  - view_timetables.py"
echo ""
echo "🎉 Deployment preparation complete!"