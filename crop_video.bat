@echo off
echo ✂️  Video Cropper Tool
echo =====================

REM Check if at least 3 arguments are provided (input, output, start_percent)
if "%3"=="" (
    echo ❌ Error: Missing required arguments
    echo.
    echo Usage: crop_video.bat input_video.mp4 output_video.mp4 start_percent [end_percent]
    echo        crop_video.bat input_video.mp4 output_video.mp4 --percent start_percent [end_percent]
    echo        crop_video.bat input_video.mp4 output_video.mp4 --time start_seconds [end_seconds]
    echo.
    echo Examples:
    echo   crop_video.bat video.mp4 cropped.mp4 25 75
    echo   crop_video.bat video.mp4 intro.mp4 0 25
    echo   crop_video.bat video.mp4 middle.mp4 --percent 25 75
    echo   crop_video.bat video.mp4 first10sec.mp4 --time 0 10
    echo.
    echo Percentage Examples:
    echo   First quarter:  0 25
    echo   Middle half:   25 75  
    echo   Last third:    66.67 100
    echo   First 60%%:     0 60
    pause
    exit /b 1
)

echo ✂️  Running video cropper...

REM Check if using time or percent mode
if "%3"=="--percent" (
    echo 📊 Mode: Percentage-based cropping
    echo Command: C:/Python/python.exe crop_video.py "%1" "%2" --percent %4 %5
    echo.
    C:/Python/python.exe crop_video.py "%1" "%2" --percent %4 %5
) else if "%3"=="--time" (
    echo ⏰ Mode: Time-based cropping
    echo Command: C:/Python/python.exe crop_video.py "%1" "%2" --time %4 %5
    echo.
    C:/Python/python.exe crop_video.py "%1" "%2" --time %4 %5
) else (
    REM Default percentage mode
    echo 📊 Mode: Percentage-based cropping (default)
    if "%4"=="" (
        echo Command: C:/Python/python.exe crop_video.py "%1" "%2" --percent %3 100
        echo.
        C:/Python/python.exe crop_video.py "%1" "%2" --percent %3 100
    ) else (
        echo Command: C:/Python/python.exe crop_video.py "%1" "%2" --percent %3 %4
        echo.
        C:/Python/python.exe crop_video.py "%1" "%2" --percent %3 %4
    )
)

echo.
echo ✅ Video cropping process completed!
pause