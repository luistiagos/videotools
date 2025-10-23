@echo off
echo 🎬 Video Combiner Tool
echo =====================

REM Check if at least 2 arguments are provided
if "%2"=="" (
    echo ❌ Error: At least 2 video files are required
    echo.
    echo Usage: combine_videos.bat video1.mp4 video2.mp4 [video3.mp4 ...]
    echo        combine_videos.bat video1.mp4 video2.mp4 -o output.mp4
    echo        combine_videos.bat video1.mp4 video2.mp4 --fps 30
    echo        combine_videos.bat video1.mp4 video2.mp4 --resolution 1920x1080
    echo.
    echo Examples:
    echo   combine_videos.bat rvideo.mp4 rvideo_reversed.mp4
    echo   combine_videos.bat video1.mp4 video2.mp4 video3.mp4 -o my_combined_video.mp4
    echo   combine_videos.bat vid1.mp4 vid2.mp4 --fps 30 --resolution 720x720
    pause
    exit /b 1
)

echo 📹 Running video combiner...
echo Command: C:/Python/python.exe combine_videos.py %*
echo.

C:/Python/python.exe combine_videos.py %*

echo.
echo ✅ Video combination process completed!
pause