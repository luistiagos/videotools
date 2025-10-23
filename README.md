# 🎬 Video Reverser - Complete Python Solution

A comprehensive Python application to reverse/revert video files using OpenCV with advanced features and user-friendly interface.

![Python](https://img.shields.io/badge/python-v3.6+-blue.svg)
![OpenCV](https://img.shields.io/badge/opencv-v4.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

- ✅ **Reverse any video format** supported by OpenCV (MP4, AVI, MOV, MKV, WMV, FLV, WEBM)
- ✅ **Command-line interface** with intuitive arguments
- ✅ **Batch processing** for multiple videos
- ✅ **Interactive mode** with user-friendly prompts
- ✅ **Progress bars** with detailed processing information
- ✅ **Memory usage estimation** and warnings
- ✅ **Customizable output** filename and frame rate
- ✅ **Error handling** with clear error messages
- ✅ **File size reporting** for input and output videos
- ✅ **Maintains original quality** and resolution

## 🚀 Quick Start

### 1. Installation

Clone or download the project files, then install dependencies:

```bash
pip install -r requirements.txt
```

### 2. Basic Usage

```bash
# Reverse a single video
python reverse_video.py your_video.mp4

# With custom output name
python reverse_video.py input.mp4 -o reversed_output.mp4

# With custom frame rate
python reverse_video.py input.mp4 --fps 30
```

### 3. Batch Processing

```bash
# Process all videos in a directory
python reverse_video.py --batch ./input_videos --output-dir ./reversed_videos
```

## 📖 Detailed Usage

### Command Line Interface

```bash
python reverse_video.py [OPTIONS] INPUT_VIDEO
```

#### Arguments:
- `INPUT_VIDEO` - Path to the input video file (required for single file mode)

#### Options:
- `-o, --output` - Custom output file path
- `--fps` - Custom frame rate for output video
- `--batch` - Process all videos in specified directory
- `--output-dir` - Output directory for batch processing

#### Examples:

```bash
# Basic reversal
python reverse_video.py vacation_video.mp4

# Custom output and FPS
python reverse_video.py dance.mp4 -o reversed_dance.mp4 --fps 60

# Batch process all videos in a folder
python reverse_video.py --batch ./my_videos --output-dir ./reversed_videos

# Help and usage information
python reverse_video.py --help
```

### Python Script Usage

```python
from reverse_video import reverse_video, batch_reverse_videos

# Single video reversal
success = reverse_video("input.mp4", "output.mp4", fps=30.0)

# Batch processing
successful_files = batch_reverse_videos("./videos", "./reversed")
```

### Interactive Mode

Run the example script for an interactive experience:

```bash
python example_usage.py
```

This provides a menu-driven interface to:
- Reverse single videos
- Batch process directories
- Create sample directory structures
- Test different features

## 📁 Project Structure

```
video_reverser/
├── reverse_video.py      # Main script with all functionality
├── example_usage.py      # Interactive examples and demos
├── requirements.txt      # Python dependencies
├── README.md            # This documentation
├── setup.py             # Installation script (optional)
├── sample_videos/       # Directory for test videos
├── reversed_videos/     # Output directory
└── test_videos/         # Additional test directory
```

## 🔧 Technical Details

### Supported Formats

| Format | Extension | Read | Write |
|--------|-----------|------|-------|
| MP4    | .mp4      | ✅    | ✅     |
| AVI    | .avi      | ✅    | ✅     |
| MOV    | .mov      | ✅    | ✅     |
| MKV    | .mkv      | ✅    | ✅     |
| WMV    | .wmv      | ✅    | ✅     |
| FLV    | .flv      | ✅    | ✅     |
| WEBM   | .webm     | ✅    | ✅     |

### Performance Characteristics

- **Memory Usage**: All frames are loaded into memory
- **Processing Speed**: Depends on video length, resolution, and system specs
- **Quality**: Maintains original video quality and resolution

### Memory Requirements

| Video Quality | Duration | Approximate RAM Usage |
|---------------|----------|-----------------------|
| 480p          | 1 minute | 200-400 MB           |
| 720p          | 1 minute | 500 MB - 1 GB        |
| 1080p         | 1 minute | 1-2 GB                |
| 4K            | 1 minute | 4-8 GB                |

## 🛠️ Advanced Features

### Batch Processing

Process multiple videos automatically:

```python
from reverse_video import batch_reverse_videos

# Process all videos in a directory
successful_files = batch_reverse_videos(
    directory_path="./input_videos",
    output_dir="./reversed_videos"
)

print(f"Successfully processed {len(successful_files)} videos")
```

### Custom Frame Rates

Control output video speed:

```python
# Make video play slower in reverse
reverse_video("input.mp4", "slow_reverse.mp4", fps=15)

# Make video play faster in reverse
reverse_video("input.mp4", "fast_reverse.mp4", fps=60)
```

### Memory Management

The script includes automatic memory estimation and warnings:

- Calculates expected memory usage before processing
- Warns users about high memory requirements
- Provides option to cancel processing for large videos

## 🐛 Troubleshooting

### Common Issues and Solutions

#### 1. "Could not open video file"
**Cause**: File doesn't exist or unsupported format
**Solution**: 
- Check file path is correct
- Ensure file format is supported
- Try with a different video file

#### 2. "Could not create output video file"
**Cause**: Permission issues or invalid output path
**Solution**:
- Check write permissions in output directory
- Ensure output directory exists
- Try different output path

#### 3. Memory errors
**Cause**: Video too large for available RAM
**Solution**:
- Close other applications
- Use system with more RAM
- Process shorter video segments
- Consider using external tools for very large videos

#### 4. Slow processing
**Cause**: Large video or limited system resources
**Solution**:
- Process during low system usage
- Close unnecessary applications
- Consider batch processing during off-hours

### Performance Tips

1. **Close unnecessary applications** before processing large videos
2. **Use SSD storage** for faster read/write operations
3. **Process videos in smaller batches** for better resource management
4. **Monitor system resources** during processing

## 📊 Output Information

The script provides detailed information during processing:

```
🎬 Video Reversal Information:
📁 Input video: sample_video.mp4
💾 Output video: sample_video_reversed.mp4
🎞️  Total frames: 1800
⚡ Original FPS: 30.00
⚡ Output FPS: 30.00
📺 Resolution: 1920x1080
💾 Estimated memory usage: 1247.0 MB

🔄 Reading frames...
Loading frames: 100%|████████████| 1800/1800 [00:15<00:00, 119.5frame/s]
✅ Successfully loaded 1800 frames

🔄 Writing reversed video...
Writing frames: 100%|████████████| 1800/1800 [00:12<00:00, 147.2frame/s]

✅ Video successfully reversed and saved as: sample_video_reversed.mp4
📊 Input file size: 45.2 MB
📊 Output file size: 44.8 MB
```

## 🤝 Contributing

Contributions are welcome! Here are ways you can help:

1. **Report bugs** - Open an issue with details
2. **Suggest features** - Propose new functionality
3. **Submit pull requests** - Contribute code improvements
4. **Improve documentation** - Help make instructions clearer
5. **Test on different systems** - Verify compatibility

## 📄 License

This project is open source and available under the **MIT License**.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

## 🙏 Acknowledgments

- **OpenCV** - Computer vision library that makes this possible
- **tqdm** - Progress bars for better user experience
- **Python community** - For the amazing ecosystem

## 📞 Support

If you encounter any issues or have questions:

1. Check the **Troubleshooting** section above
2. Review the **examples** in `example_usage.py`
3. Open an issue with detailed information about your problem

---

**Happy video reversing! 🎬✨**