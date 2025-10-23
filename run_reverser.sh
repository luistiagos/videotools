#!/bin/bash
# Shell script to easily run video reversal on Linux/Mac
# Usage: ./run_reverser.sh input_video.mp4

echo "🎬 Video Reverser - Shell Script"
echo "================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed"
    echo "Please install Python 3.6+ and try again"
    exit 1
fi

# Check if input file is provided
if [ $# -eq 0 ]; then
    echo "Usage: $0 input_video.mp4 [output_video.mp4]"
    echo ""
    echo "Examples:"
    echo "  $0 my_video.mp4"
    echo "  $0 my_video.mp4 reversed_video.mp4"
    echo ""
    exit 1
fi

# Check if input file exists
if [ ! -f "$1" ]; then
    echo "❌ Error: Input file '$1' not found"
    exit 1
fi

echo "📁 Input file: $1"

# Install dependencies if needed
echo "🔍 Checking dependencies..."
if ! python3 -c "import cv2, tqdm" &> /dev/null; then
    echo "📦 Installing required packages..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "❌ Error: Failed to install dependencies"
        exit 1
    fi
fi

# Run the video reverser
echo "🚀 Starting video reversal..."
if [ $# -eq 1 ]; then
    python3 reverse_video.py "$1"
else
    python3 reverse_video.py "$1" -o "$2"
fi

if [ $? -eq 0 ]; then
    echo "✅ Video reversal completed successfully!"
else
    echo "❌ Video reversal failed"
    exit 1
fi