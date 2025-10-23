# 🎬 Video Processing Suite - Complete Python Solution

A comprehensive Python toolkit for advanced video processing including video reversal and video combination with professional-grade features.

![Python](https://img.shields.io/badge/python-v3.6+-blue.svg)
![OpenCV](https://img.shields.io/badge/opencv-v4.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

### 🔄 Video Reverser
- ✅ **Reverse any video format** supported by OpenCV (MP4, AVI, MOV, MKV, WMV, FLV, WEBM)
- ✅ **Maintains original quality** and resolution
- ✅ **Customizable output** filename and frame rate
- ✅ **Memory usage estimation** and warnings

### 🎞️ Video Combiner (NEW! 🎉)
- ✅ **Combine 2 or more videos** sequentially 
- ✅ **Smart resolution handling** with multiple methods (stretch, pad, crop)
- ✅ **Auto-detect video properties** (FPS, resolution, duration)
- ✅ **Customizable output settings** (FPS, resolution, quality)
- ✅ **Mixed format support** - combine different video formats
- ✅ **Memory-efficient processing** with detailed progress tracking

### 🛠️ Common Features
- ✅ **Command-line interface** with intuitive arguments
- ✅ **Batch processing** for multiple videos
- ✅ **Progress bars** with detailed processing information
- ✅ **Error handling** with clear error messages
- ✅ **File size reporting** for input and output videos

## 🚀 Quick Start

### 1. Installation

```bash
pip install -r requirements.txt
```

### 2. Video Reversal

```bash
# Basic reversal
python reverse_video.py your_video.mp4

# With custom settings
python reverse_video.py input.mp4 -o reversed_output.mp4 --fps 30
```

### 3. Video Combination

```bash
# Combine 2 videos
python combine_videos.py video1.mp4 video2.mp4

# Combine with custom output
python combine_videos.py video1.mp4 video2.mp4 video3.mp4 -o combined_result.mp4

# Combine with specific resolution and FPS
python combine_videos.py vid1.mp4 vid2.mp4 --resolution 1920x1080 --fps 30
```

## 📖 Detailed Usage

### Video Reverser

```bash
python reverse_video.py [OPTIONS] INPUT_VIDEO
```

#### Options:
- `-o, --output` - Custom output file path
- `--fps` - Custom frame rate for output video

#### Examples:
```bash
python reverse_video.py vacation.mp4
python reverse_video.py dance.mp4 -o reversed_dance.mp4 --fps 60
```

### Video Combiner

```bash
python combine_videos.py [OPTIONS] VIDEO1 VIDEO2 [VIDEO3 ...]
```

#### Options:
- `-o, --output` - Output file path (default: combined_video.mp4)
- `--fps` - Target FPS for output video
- `--resolution` - Target resolution as WIDTHxHEIGHT (e.g., 1920x1080)
- `--resize-method` - How to handle different resolutions: stretch, pad, crop

#### Examples:
```bash
# Basic combination
python combine_videos.py video1.mp4 video2.mp4

# Custom output and settings
python combine_videos.py vid1.mp4 vid2.mp4 vid3.mp4 -o my_movie.mp4 --fps 30

# Handle resolution differences with padding
python combine_videos.py different_res1.mp4 different_res2.mp4 --resize-method pad --resolution 1920x1080
```

### Batch Scripts (Windows)

```bash
# Easy video reversal
reverse_videos.bat your_video.mp4

# Easy video combination
combine_videos.bat video1.mp4 video2.mp4 video3.mp4
```

## 🎛️ Resize Methods for Video Combination

When combining videos with different resolutions, choose from these methods:

### 1. Stretch (Default)
- Stretches video to fit target resolution
- May distort aspect ratio
- **Best for**: When you want all content visible and don't mind distortion

### 2. Pad
- Maintains aspect ratio with black borders
- No content loss or distortion
- **Best for**: When maintaining aspect ratio is important

### 3. Crop
- Crops video to fit target resolution
- May lose some content at edges
- **Best for**: When you want to fill the frame completely

## 💻 Python API Usage

### Video Reversal
```python
from reverse_video import reverse_video

# Basic reversal
success = reverse_video("input.mp4")

# With custom settings
success = reverse_video("input.mp4", "output.mp4", fps=30.0)
```

### Video Combination
```python
from combine_videos import combine_videos

# Basic combination
video_list = ["video1.mp4", "video2.mp4", "video3.mp4"]
success = combine_videos(video_list)

# Advanced combination
success = combine_videos(
    video_files=["vid1.mp4", "vid2.mp4"], 
    output_path="result.mp4",
    target_fps=30.0,
    target_resolution=(1920, 1080),
    resize_method='pad'
)
```

## 📁 Project Structure

```
video_processing_suite/
├── reverse_video.py          # Video reversal functionality
├── combine_videos.py         # Video combination functionality  
├── example_usage.py          # Video reversal examples
├── example_combine_usage.py  # Video combination examples
├── requirements.txt          # Python dependencies
├── reverse_videos.bat        # Windows batch script for reversal
├── combine_videos.bat        # Windows batch script for combination
├── README.md                # This documentation
└── setup.py                 # Installation script
```

## 🔧 Technical Details

### Supported Formats

| Format | Extension | Read | Write | Notes |
|--------|-----------|------|-------|-------|
| MP4    | .mp4      | ✅    | ✅     | Recommended |
| AVI    | .avi      | ✅    | ✅     | Good compatibility |
| MOV    | .mov      | ✅    | ✅     | Apple format |
| MKV    | .mkv      | ✅    | ✅     | High quality |
| WMV    | .wmv      | ✅    | ✅     | Windows format |
| FLV    | .flv      | ✅    | ✅     | Flash video |
| WEBM   | .webm     | ✅    | ✅     | Web optimized |

### Performance Guidelines

#### Memory Usage (Video Reversal)
| Video Quality | Duration | RAM Usage |
|---------------|----------|-----------|
| 480p          | 1 minute | 200-400 MB |
| 720p          | 1 minute | 500MB-1GB |
| 1080p         | 1 minute | 1-2 GB |
| 4K            | 1 minute | 4-8 GB |

#### Processing Speed (Video Combination)
- **Reading speed**: 300-700 frames/second
- **Writing speed**: 200-500 frames/second  
- **Factors**: Video resolution, system specs, storage speed

## 🎯 Real-World Examples

### 1. Create a Before/After Video
```bash
# Combine original and reversed video
python combine_videos.py original.mp4 original_reversed.mp4 -o before_after.mp4
```

### 2. Make a Video Loop
```bash
# Combine a video with its reverse for seamless loop
python combine_videos.py video.mp4 video_reversed.mp4 -o seamless_loop.mp4
```

### 3. Create a Multi-Part Story
```bash
# Combine multiple video segments
python combine_videos.py intro.mp4 main_content.mp4 outro.mp4 -o complete_story.mp4
```

### 4. Standardize Video Collection
```bash
# Combine videos with consistent resolution and FPS
python combine_videos.py *.mp4 --resolution 1920x1080 --fps 30 --resize-method pad
```

## 🛠️ Advanced Features

### Automatic Video Analysis
The combiner analyzes each input video and provides detailed information:
- Resolution and aspect ratio
- Frame rate and total frames
- Duration and file size
- Estimated processing requirements

### Smart Resolution Handling
When combining videos with different resolutions:
- Automatically detects resolution mismatches
- Offers multiple resize strategies
- Maintains quality and aspect ratios when possible
- Provides warnings about potential quality loss

### Memory Management
Both tools include intelligent memory management:
- Pre-processing memory estimation
- Warnings for high memory usage
- Progress tracking with ETA
- Graceful handling of large files

## 🚨 Troubleshooting

### Common Issues

#### Video Reversal
```
❌ "Could not open video file"
✅ Solution: Check file path and format

❌ Memory errors with large videos  
✅ Solution: Close other apps, use system with more RAM

❌ Slow processing
✅ Solution: Use SSD storage, process during low usage
```

#### Video Combination
```
❌ "At least 2 video files required"
✅ Solution: Provide 2 or more video files

❌ Resolution mismatch warnings
✅ Solution: Use --resize-method option (pad/crop/stretch)

❌ "Could not create output video file"
✅ Solution: Check write permissions and disk space
```

### Performance Tips

1. **Use SSD storage** for faster I/O operations
2. **Close unnecessary applications** before processing
3. **Process videos in batches** during off-peak hours
4. **Monitor system resources** during long operations
5. **Use appropriate resize methods** for your use case

## 📊 Output Examples

### Video Reversal Output
```
🎬 Starting video reversal...
📁 Input video: sample.mp4
💾 Output video: sample_reversed.mp4
🎞️  Total frames: 241
⚡ Original FPS: 48.00
📺 Resolution: 624x624
💾 Estimated memory usage: 268.5 MB

🔄 Reading frames...
Loading frames: 100%|██████████| 241/241 [00:00<00:00, 693.12frame/s]

🔄 Writing reversed video...
Writing frames: 100%|██████████| 241/241 [00:00<00:00, 386.68frame/s]

✅ Video successfully reversed!
```

### Video Combination Output
```
🎬 Starting video combination...
📁 Input videos: 3 files

📊 Analyzing input videos...
   1. video1.mp4
      📺 Resolution: 1920x1080, ⚡ FPS: 30.00, ⏱️ Duration: 15.2s
   2. video2.mp4  
      📺 Resolution: 1280x720, ⚡ FPS: 24.00, ⏱️ Duration: 8.5s
   3. video3.mp4
      📺 Resolution: 1920x1080, ⚡ FPS: 30.00, ⏱️ Duration: 12.1s

🎯 Output Configuration:
💾 Output file: combined_video.mp4
📺 Target resolution: 1920x1080
⚡ Target FPS: 30.00
⏱️ Total duration: 35.8s

⚠️ Resolution differences detected. Using 'stretch' method.

🔄 Combining videos...
Processing frames: 100%|██████████| 1074/1074 [00:08<00:00, 129.5frame/s]

✅ Video combination completed successfully!
💾 Output size: 45.2 MB
🎉 Combined 3 videos into one!
```

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **🐛 Report bugs** - Open detailed issue reports
2. **💡 Suggest features** - Propose new functionality  
3. **🔧 Submit pull requests** - Contribute code improvements
4. **📖 Improve documentation** - Help make instructions clearer
5. **🧪 Test compatibility** - Verify on different systems and formats

## 📄 License

This project is licensed under the **MIT License** - see the LICENSE file for details.

## 🙏 Acknowledgments

- **OpenCV** - Powerful computer vision library
- **tqdm** - Beautiful progress bars
- **NumPy** - Numerical computing foundation
- **Python community** - For the amazing ecosystem

## 📞 Support

Need help? Here's how to get support:

1. 📖 **Check the documentation** - Review this README and examples
2. 🔍 **Search existing issues** - Your question might already be answered
3. 🐛 **Create a new issue** - Provide detailed information about your problem
4. 💬 **Join discussions** - Participate in project discussions

---

**🎬 Happy video processing! ✨**

*Transform your videos with professional-grade Python tools* 🎥🚀