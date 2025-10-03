@echo off
echo.
echo ================================
echo CS Department Timetable Generator
echo ================================
echo.
echo Generating new timetables...
echo.

python timetable_generator.py
echo.
echo Creating individual HTML files...
echo.
python generate_individual_timetables.py

echo.
echo ================================
echo Generation Complete!
echo ================================
echo.
echo Files created:
echo - timetables.json (data)
echo - session_A_timetable.html (Session A)
echo - session_B_timetable.html (Session B) 
echo - session_C_timetable.html (Session C)
echo - index.html (master overview)
echo.
echo Open index.html in your browser to view all timetables
echo.
pause