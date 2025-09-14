@echo off
echo Canteen Management System Setup
echo ================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check if pip is available
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo pip is not available
    echo Please ensure pip is installed with Python
    pause
    exit /b 1
)

echo Python is installed
echo.

REM Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt
if errorlevel 1 (
    echo Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo Dependencies installed successfully!
echo.
echo Next steps:
echo 1. Create MySQL database: canteen_db
echo 2. Update database settings in canteen_project/settings.py
echo 3. Run: python manage.py makemigrations
echo 4. Run: python manage.py migrate
echo 5. Run: python manage.py seed_data
echo 6. Run: python manage.py runserver
echo.
echo For detailed instructions, see SETUP_INSTRUCTIONS.md
pause
