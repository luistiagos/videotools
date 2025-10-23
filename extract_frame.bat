@echo off
echo 📸 Frame Extractor Tool
echo =======================

REM Check if at least 2 arguments are provided
if "%2"=="" (
    echo ❌ Error: Missing required arguments
    echo.
    echo Usage: extract_frame.bat input_video.mp4 extraction_type [options]
    echo.
    echo Extraction Types:
    echo   --last                     Extract last frame
    echo   --first                    Extract first frame
    echo   --time [seconds]           Extract frame at specific time
    echo   --multiple [number]        Extract multiple frames
    echo.
    echo Optional Parameters:
    echo   -o [filename]             Output filename
    echo   --format [jpg^|png^|bmp]    Image format (default: jpg)
    echo   --output-dir [directory]   Output directory for multiple frames
    echo.
    echo Examples:
    echo   extract_frame.bat video.mp4 --last
    echo   extract_frame.bat video.mp4 --first -o first.png --format png
    echo   extract_frame.bat video.mp4 --time 10.5
    echo   extract_frame.bat video.mp4 --multiple 5 --output-dir frames
    echo.
    pause
    exit /b 1
)

echo 📸 Running frame extractor...
echo Command: C:/Python/python.exe extract_frames.py %*
echo.

C:/Python/python.exe extract_frames.py %*

echo.
echo ✅ Frame extraction process completed!
pause