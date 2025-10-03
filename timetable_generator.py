"""
Computer Science Department Timetable Generator
Generates automatic weekly timetables for 3 sessions (A, B, C)
"""

import random
from datetime import datetime
import json

class TimetableGenerator:
    def __init__(self):
        # Session-specific staff and course assignments
        self.session_staff_courses = {
            "A": {
                "Kartheeswari": ["Tamil"],
                "Vaitheswari": ["English"],
                "Kanaga": ["Maths"],
                "Devi": ["Information Technology"],
                "Dhanam": ["C", "C Lab"],
                "Ruth": ["PST"]
            },
            "B": {
                "Lalitha": ["Tamil"],
                "Simi": ["English"],
                "Jayabala": ["Maths"],
                "Sowbaranika": ["Python", "Python Lab"],
                "Ruth": ["Multimedia System"]
            },
            "C": {
                "Devi": ["Big Data"],
                "K. Devi": ["Operating System"],
                "Dhanam": ["Software Engineering"],
                "Ruth": ["DBMS", "RDBMS"],
                "Sowbaranika": ["Project Lab"]
            }
        }
        
        # Session-specific courses
        self.session_courses = {
            "A": ["Tamil", "English", "Maths", "Information Technology", "C", "PST", "C Lab"],
            "B": ["Tamil", "English", "Maths", "Python", "Multimedia System", "Python Lab"],
            "C": ["Big Data", "Operating System", "Software Engineering", "DBMS", "Project Lab", "RDBMS"]
        }
        
        # Sessions
        self.sessions = ["A", "B", "C"]
        
        # Time slots (5 periods per day)
        self.time_slots = [
            "9:00-10:00",
            "10:00-11:00", 
            "11:15-12:15",  # 15 min break after 2nd period
            "12:15-1:15",
            "2:15-3:15"     # 1 hour lunch break
        ]
        
        # Days of the week
        self.days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        
        # Generated timetables
        self.timetables = {}
    
    def get_staff_for_course(self, course, session):
        """Get the staff member who handles a specific course in a specific session"""
        session_staff = self.session_staff_courses.get(session, {})
        for staff, courses in session_staff.items():
            if course in courses:
                return staff
        return "Not Assigned"
    
    def generate_session_timetable(self, session):
        """Generate timetable for a specific session"""
        timetable = {}
        
        # Initialize empty timetable
        for day in self.days:
            timetable[day] = {}
            for time_slot in self.time_slots:
                timetable[day][time_slot] = {"course": "Free", "staff": "-"}
        
        # Get courses for this session
        session_courses = self.session_courses.get(session, [])
        
        # Create a pool of courses with repetitions for better distribution
        course_pool = []
        for course in session_courses:
            # Add each course multiple times for better weekly distribution
            if "Lab" in course:
                course_pool.extend([course] * 3)  # More lab sessions
            else:
                course_pool.extend([course] * 2)  # Regular courses twice
        
        # Shuffle for randomness
        random.shuffle(course_pool)
        
        # Fill the timetable
        course_index = 0
        for day in self.days:
            for time_slot in self.time_slots:
                if course_index < len(course_pool):
                    course = course_pool[course_index]
                    staff = self.get_staff_for_course(course, session)
                    timetable[day][time_slot] = {"course": course, "staff": staff}
                    course_index += 1
                else:
                    # If we run out of courses, add some free periods or repeat important courses
                    if random.random() < 0.3:  # 30% chance of free period
                        timetable[day][time_slot] = {"course": "Free", "staff": "-"}
                    else:
                        # Repeat an important course from this session
                        if session_courses:
                            course = random.choice(session_courses[:3])  # Pick from first 3 courses
                            staff = self.get_staff_for_course(course, session)
                            timetable[day][time_slot] = {"course": course, "staff": staff}
        
        return timetable
    
    def generate_all_timetables(self):
        """Generate timetables for all sessions"""
        print("Generating timetables for all sessions...")
        for session in self.sessions:
            print(f"Generating timetable for Session {session}...")
            self.timetables[session] = self.generate_session_timetable(session)
        print("All timetables generated successfully!")
    
    def display_session_timetable(self, session):
        """Display timetable for a specific session"""
        if session not in self.timetables:
            print(f"Timetable for Session {session} not found!")
            return
        
        print(f"\n{'='*80}")
        print(f"COMPUTER SCIENCE DEPARTMENT - SESSION {session} TIMETABLE")
        print(f"{'='*80}")
        
        # Header
        print(f"{'Time/Day':<12}", end="")
        for day in self.days:
            print(f"{day:<15}", end="")
        print()
        print("-" * 80)
        
        # Timetable rows
        for time_slot in self.time_slots:
            print(f"{time_slot:<12}", end="")
            for day in self.days:
                entry = self.timetables[session][day][time_slot]
                course = entry['course'][:12]  # Truncate long course names
                print(f"{course:<15}", end="")
            print()
        
        print("-" * 80)
        print(f"Staff Details for Session {session}:")
        session_staff = self.session_staff_courses.get(session, {})
        for staff, courses in session_staff.items():
            print(f"  {staff}: {', '.join(courses)}")
        print()
    
    def display_all_timetables(self):
        """Display timetables for all sessions"""
        for session in self.sessions:
            self.display_session_timetable(session)
    
    def save_timetables_to_file(self, filename="timetables.json"):
        """Save all timetables to a JSON file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.timetables, f, indent=2)
            print(f"Timetables saved to {filename}")
        except Exception as e:
            print(f"Error saving timetables: {e}")
    
    def create_detailed_staff_timetable(self):
        """Create a detailed view showing staff schedules across all sessions"""
        print(f"\n{'='*100}")
        print("DETAILED STAFF SCHEDULE - ALL SESSIONS")
        print(f"{'='*100}")
        
        # Collect all unique staff members across all sessions
        all_staff = set()
        for session_staff in self.session_staff_courses.values():
            all_staff.update(session_staff.keys())
        
        for staff in sorted(all_staff):
            # Find courses for this staff across all sessions
            staff_courses_all = []
            for session, session_staff in self.session_staff_courses.items():
                if staff in session_staff:
                    staff_courses_all.extend([f"{course} (Session {session})" for course in session_staff[staff]])
            
            print(f"\n{staff.upper()} - Courses: {', '.join(staff_courses_all)}")
            print("-" * 60)
            
            # Show this staff member's schedule across all sessions
            for session in self.sessions:
                print(f"\nSession {session}:")
                staff_found = False
                for day in self.days:
                    day_schedule = []
                    for time_slot in self.time_slots:
                        entry = self.timetables[session][day][time_slot]
                        if entry['staff'] == staff:
                            day_schedule.append(f"{time_slot}: {entry['course']}")
                            staff_found = True
                    
                    if day_schedule:
                        print(f"  {day}: {' | '.join(day_schedule)}")
                
                if not staff_found:
                    print(f"  No classes assigned in Session {session}")
            print("-" * 60)

if __name__ == "__main__":
    # Set random seed for reproducible results (optional)
    random.seed(42)
    
    print("🎓 COMPUTER SCIENCE DEPARTMENT TIMETABLE GENERATOR")
    print("=" * 60)
    
    # Initialize generator
    generator = TimetableGenerator()
    
    print("Staff and Course Assignments by Session:")
    for session, session_staff in generator.session_staff_courses.items():
        print(f"  Session {session}:")
        for staff, courses in session_staff.items():
            print(f"    📚 {staff}: {', '.join(courses)}")
    
    print(f"\n🏫 Sessions: {', '.join(generator.sessions)}")
    print(f"📅 Days: {', '.join(generator.days)}")
    print(f"⏰ Time Slots: {len(generator.time_slots)} periods per day\n")
    
    # Generate all timetables
    generator.generate_all_timetables()
    
    # Display all timetables
    generator.display_all_timetables()
    
    # Show detailed staff schedules
    generator.create_detailed_staff_timetable()
    
    # Save to file
    generator.save_timetables_to_file()
    
    print("\n✅ Timetable generation completed!")
    print("📄 Timetables saved to 'timetables.json'")
    print("\nTo regenerate with different randomization, run the script again!")