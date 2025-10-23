@echo off
REM Batch script to easily run video reversal on Windows
REM Usage: run_reverser.bat input_video.mp4

echo 🎬 Video Reverser - Windows Batch Script
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.6+ and try again
    pause
    exit /b 1
)

REM Check if input file is provided
if "%~1"=="" (
    echo Usage: %0 input_video.mp4 [output_video.mp4]
    echo.
    echo Examples:
    echo   %0 my_video.mp4
    echo   %0 my_video.mp4 reversed_video.mp4
    echo.
    pause
    exit /b 1
)

REM Check if input file exists
if not exist "%~1" (
    echo ❌ Error: Input file "%~1" not found
    pause
    exit /b 1
)

echo 📁 Input file: %~1

REM Install dependencies if needed
echo 🔍 Checking dependencies...
pip show opencv-python >nul 2>&1
if errorlevel 1 (
    echo 📦 Installing required packages...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Error: Failed to install dependencies
        pause
        exit /b 1
    )
)

REM Run the video reverser
echo 🚀 Starting video reversal...
if "%~2"=="" (
    python reverse_video.py "%~1"
) else (
    python reverse_video.py "%~1" -o "%~2"
)

if errorlevel 1 (
    echo ❌ Video reversal failed
) else (
    echo ✅ Video reversal completed successfully!
)

echo.
echo Press any key to exit...
pause >nul