"""
Individual Session Timetable Generator
Creates separate HTML files for each session (A, B, C)
"""

from timetable_generator import TimetableGenerator
import json

def generate_html_timetable(session, timetable, staff_courses):
    """Generate HTML timetable for a session"""
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CS Department - Session {session} Timetable</title>
    <style>
        body {{
            font-family: 'Arial', sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .header {{
            text-align: center;
            color: #2c3e50;
            margin-bottom: 30px;
        }}
        .timetable {{
            width: 100%;
            border-collapse: collapse;
            background-color: white;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            margin-bottom: 20px;
        }}
        .timetable th, .timetable td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: center;
        }}
        .timetable th {{
            background-color: #3498db;
            color: white;
            font-weight: bold;
        }}
        .timetable tr:nth-child(even) {{
            background-color: #f8f9fa;
        }}
        .timetable tr:hover {{
            background-color: #e8f4f8;
        }}
        .course-cell {{
            font-weight: bold;
            color: #2c3e50;
        }}
        .staff-cell {{
            font-size: 0.9em;
            color: #7f8c8d;
            font-style: italic;
        }}
        .free-period {{
            background-color: #ecf0f1 !important;
            color: #95a5a6;
        }}
        .staff-info {{
            background-color: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
            margin-top: 20px;
        }}
        .staff-info h3 {{
            color: #2c3e50;
            margin-bottom: 15px;
        }}
        .staff-item {{
            margin-bottom: 8px;
            padding: 5px;
            background-color: #f8f9fa;
            border-left: 4px solid #3498db;
            padding-left: 10px;
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🎓 Computer Science Department</h1>
        <h2>Session {session} - Weekly Timetable</h2>
        <p>Academic Year 2024-25</p>
    </div>
    
    <table class="timetable">
        <thead>
            <tr>
                <th>Time/Day</th>
"""
    
    # Add day headers
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    for day in days:
        html_content += f"                <th>{day}</th>\n"
    
    html_content += """            </tr>
        </thead>
        <tbody>
"""
    
    # Add timetable rows
    time_slots = ["9:00-10:00", "10:00-11:00", "11:15-12:15", "12:15-1:15", "2:15-3:15"]
    
    for time_slot in time_slots:
        html_content += f"            <tr>\n                <td><strong>{time_slot}</strong></td>\n"
        
        for day in days:
            entry = timetable[day][time_slot]
            course = entry['course']
            staff = entry['staff']
            
            if course == "Free":
                cell_class = "free-period"
                cell_content = f"<div class='course-cell'>Free Period</div>"
            else:
                cell_class = ""
                cell_content = f"<div class='course-cell'>{course}</div><div class='staff-cell'>{staff}</div>"
            
            html_content += f"                <td class='{cell_class}'>{cell_content}</td>\n"
        
        html_content += "            </tr>\n"
    
    html_content += """        </tbody>
    </table>
    
    <div class="staff-info">
        <h3>👩‍🏫 Faculty Information</h3>
"""
    
    # Add staff information
    for staff, courses in staff_courses.items():
        courses_str = ", ".join(courses)
        html_content += f"        <div class='staff-item'><strong>{staff}:</strong> {courses_str}</div>\n"
    
    html_content += """    </div>
    
    <div style="text-align: center; margin-top: 30px; color: #7f8c8d;">
        <p>Generated automatically by CS Department Timetable Generator</p>
        <p>For any queries, contact the Department Office</p>
    </div>
</body>
</html>
"""
    
    return html_content

def main():
    # Generate timetables
    generator = TimetableGenerator()
    generator.generate_all_timetables()
    
    # Create individual HTML files for each session
    for session in generator.sessions:
        timetable = generator.timetables[session]
        session_staff_courses = generator.session_staff_courses.get(session, {})
        html_content = generate_html_timetable(session, timetable, session_staff_courses)
        
        filename = f"session_{session}_timetable.html"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ Created {filename}")
    
    print("\n🎉 Individual session timetables created successfully!")
    print("📁 Files created:")
    for session in generator.sessions:
        print(f"   📄 session_{session}_timetable.html")

if __name__ == "__main__":
    main()