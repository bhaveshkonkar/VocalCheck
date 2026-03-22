@echo off
REM Startup script for Vocal Check Application on Windows

echo.
echo ========================================
echo   VOCAL CHECK - Startup Script
echo ========================================
echo.

REM Check if venv exists
if not exist "venv\Scripts\activate.bat" (
    echo ERROR: Virtual environment not found!
    echo Please create it with: python -m venv venv
    pause
    exit /b 1
)

REM Activate venv
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Run diagnostic check
echo.
echo Running setup check...
python check_setup.py

REM Check if errors were found
if errorlevel 1 (
    echo.
    echo Some checks failed. Please fix the issues above.
    pause
    exit /b 1
)

REM Start the app
echo.
echo Starting Vocal Check application...
echo.
python app.py

pause
