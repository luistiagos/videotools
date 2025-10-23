import cv2
import os
import argparse
from tqdm import tqdm

def get_video_info(video_path):
    """
    Get basic information about a video file.
    
    Args:
        video_path (str): Path to the video file
    
    Returns:
        dict: Video information or None if error
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return None
    
    info = {
        'fps': cap.get(cv2.CAP_PROP_FPS),
        'width': int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
        'height': int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT)),
        'frame_count': int(cap.get(cv2.CAP_PROP_FRAME_COUNT)),
        'duration': cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS) if cap.get(cv2.CAP_PROP_FPS) > 0 else 0
    }
    cap.release()
    return info

def extract_last_frame(input_video, output_image=None, image_format='jpg'):
    """
    Extract the last frame of a video and save it as an image.
    
    Args:
        input_video (str): Path to input video file
        output_image (str, optional): Path to output image file
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Validate input
    if not os.path.exists(input_video):
        print(f"❌ Error: Input video file '{input_video}' not found.")
        return False
    
    # Validate image format
    valid_formats = ['jpg', 'jpeg', 'png', 'bmp', 'tiff', 'tif']
    if image_format.lower() not in valid_formats:
        print(f"❌ Error: Unsupported image format '{image_format}'. Supported: {valid_formats}")
        return False
    
    print("🎬 Starting last frame extraction...")
    
    # Get video information
    video_info = get_video_info(input_video)
    
    if video_info is None:
        print(f"❌ Error: Could not read video file '{input_video}'")
        return False
    
    total_frames = video_info['frame_count']
    fps = video_info['fps']
    width = video_info['width']
    height = video_info['height']
    duration = video_info['duration']
    
    # Generate output filename if not provided
    if output_image is None:
        name, _ = os.path.splitext(input_video)
        output_image = f"{name}_last_frame.{image_format.lower()}"
    
    # Display extraction information
    input_size = os.path.getsize(input_video) / (1024 * 1024)  # MB
    
    print(f"\n🎯 Frame Extraction Information:")
    print(f"📁 Input video: {input_video}")
    print(f"🖼️  Output image: {output_image}")
    print(f"📊 Input file size: {input_size:.1f} MB")
    print(f"📺 Resolution: {width}x{height}")
    print(f"⚡ FPS: {fps:.2f}")
    print(f"🎞️  Total frames: {total_frames}")
    print(f"⏱️  Total duration: {duration:.2f}s")
    print(f"🎯 Target frame: {total_frames} (last frame)")
    
    if total_frames <= 0:
        print("❌ Error: No frames found in video.")
        return False
    
    # Open video
    cap = cv2.VideoCapture(input_video)
    
    if not cap.isOpened():
        print(f"❌ Error: Could not open video file '{input_video}'")
        return False
    
    try:
        # Method 1: Try to jump directly to the last frame
        last_frame_index = total_frames - 1
        cap.set(cv2.CAP_PROP_POS_FRAMES, last_frame_index)
        
        ret, frame = cap.read()
        
        if not ret:
            print("⚠️  Direct frame access failed, reading through video...")
            # Method 2: Read through the entire video to get the last frame
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # Reset to beginning
            
            last_valid_frame = None
            frame_count = 0
            
            with tqdm(total=total_frames, desc="Reading frames", unit="frame") as pbar:
                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    last_valid_frame = frame.copy()
                    frame_count += 1
                    pbar.update(1)
            
            if last_valid_frame is None:
                print("❌ Error: Could not read any frames from video.")
                cap.release()
                return False
            
            frame = last_valid_frame
            print(f"📹 Successfully read {frame_count} frames")
    
    except Exception as e:
        print(f"❌ Error during frame extraction: {e}")
        cap.release()
        return False
    
    cap.release()
    
    # Save the frame as image
    print(f"\n💾 Saving last frame...")
    
    # Ensure output directory exists
    output_dir = os.path.dirname(output_image)
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created directory: {output_dir}")
    
    # Save image with appropriate quality settings
    if image_format.lower() in ['jpg', 'jpeg']:
        # High quality JPEG
        success = cv2.imwrite(output_image, frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
    elif image_format.lower() == 'png':
        # PNG with compression
        success = cv2.imwrite(output_image, frame, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    else:
        # Default settings for other formats
        success = cv2.imwrite(output_image, frame)
    
    if not success:
        print(f"❌ Error: Failed to save image '{output_image}'")
        return False
    
    # Verify output file
    if not os.path.exists(output_image):
        print(f"❌ Error: Output image file was not created")
        return False
    
    output_size = os.path.getsize(output_image) / 1024  # KB
    
    print(f"✅ Last frame extracted successfully!")
    print(f"🖼️  Output image: {output_image}")
    print(f"📊 Image size: {output_size:.1f} KB")
    print(f"📺 Image resolution: {width}x{height}")
    print(f"🎉 Last frame saved as {image_format.upper()} format!")
    
    return True

def extract_first_frame(input_video, output_image=None, image_format='jpg'):
    """
    Extract the first frame of a video and save it as an image.
    
    Args:
        input_video (str): Path to input video file
        output_image (str, optional): Path to output image file
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Validate input
    if not os.path.exists(input_video):
        print(f"❌ Error: Input video file '{input_video}' not found.")
        return False
    
    # Generate output filename if not provided
    if output_image is None:
        name, _ = os.path.splitext(input_video)
        output_image = f"{name}_first_frame.{image_format.lower()}"
    
    print("🎬 Starting first frame extraction...")
    
    # Open video
    cap = cv2.VideoCapture(input_video)
    
    if not cap.isOpened():
        print(f"❌ Error: Could not open video file '{input_video}'")
        return False
    
    # Read the first frame
    ret, frame = cap.read()
    cap.release()
    
    if not ret:
        print("❌ Error: Could not read the first frame.")
        return False
    
    # Save the frame
    print(f"💾 Saving first frame as: {output_image}")
    
    if image_format.lower() in ['jpg', 'jpeg']:
        success = cv2.imwrite(output_image, frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
    elif image_format.lower() == 'png':
        success = cv2.imwrite(output_image, frame, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    else:
        success = cv2.imwrite(output_image, frame)
    
    if success:
        output_size = os.path.getsize(output_image) / 1024  # KB
        print(f"✅ First frame extracted successfully!")
        print(f"🖼️  Output image: {output_image}")
        print(f"📊 Image size: {output_size:.1f} KB")
        return True
    else:
        print(f"❌ Error: Failed to save image '{output_image}'")
        return False

def extract_frame_at_time(input_video, time_seconds, output_image=None, image_format='jpg'):
    """
    Extract a frame at a specific time and save it as an image.
    
    Args:
        input_video (str): Path to input video file
        time_seconds (float): Time in seconds to extract frame
        output_image (str, optional): Path to output image file
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Validate input
    if not os.path.exists(input_video):
        print(f"❌ Error: Input video file '{input_video}' not found.")
        return False
    
    # Get video info
    video_info = get_video_info(input_video)
    if video_info is None:
        print(f"❌ Error: Could not read video file '{input_video}'")
        return False
    
    duration = video_info['duration']
    fps = video_info['fps']
    
    if time_seconds < 0 or time_seconds > duration:
        print(f"❌ Error: Time {time_seconds}s is outside video duration (0-{duration:.2f}s)")
        return False
    
    # Generate output filename if not provided
    if output_image is None:
        name, _ = os.path.splitext(input_video)
        output_image = f"{name}_frame_at_{time_seconds}s.{image_format.lower()}"
    
    print(f"🎬 Extracting frame at {time_seconds}s...")
    
    # Open video
    cap = cv2.VideoCapture(input_video)
    
    if not cap.isOpened():
        print(f"❌ Error: Could not open video file '{input_video}'")
        return False
    
    # Set position to specific time
    cap.set(cv2.CAP_PROP_POS_MSEC, time_seconds * 1000)
    
    # Read the frame
    ret, frame = cap.read()
    cap.release()
    
    if not ret:
        print(f"❌ Error: Could not read frame at {time_seconds}s.")
        return False
    
    # Save the frame
    print(f"💾 Saving frame as: {output_image}")
    
    if image_format.lower() in ['jpg', 'jpeg']:
        success = cv2.imwrite(output_image, frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
    elif image_format.lower() == 'png':
        success = cv2.imwrite(output_image, frame, [cv2.IMWRITE_PNG_COMPRESSION, 1])
    else:
        success = cv2.imwrite(output_image, frame)
    
    if success:
        output_size = os.path.getsize(output_image) / 1024  # KB
        print(f"✅ Frame extracted successfully!")
        print(f"🖼️  Output image: {output_image}")
        print(f"⏰ Time: {time_seconds}s")
        print(f"📊 Image size: {output_size:.1f} KB")
        return True
    else:
        print(f"❌ Error: Failed to save image '{output_image}'")
        return False

def extract_multiple_frames(input_video, num_frames=5, output_dir="extracted_frames", image_format='jpg'):
    """
    Extract multiple frames evenly distributed throughout the video.
    
    Args:
        input_video (str): Path to input video file
        num_frames (int): Number of frames to extract
        output_dir (str): Directory to save extracted frames
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        list: List of successfully extracted frame files
    """
    
    # Validate input
    if not os.path.exists(input_video):
        print(f"❌ Error: Input video file '{input_video}' not found.")
        return []
    
    # Get video info
    video_info = get_video_info(input_video)
    if video_info is None:
        print(f"❌ Error: Could not read video file '{input_video}'")
        return []
    
    duration = video_info['duration']
    
    print(f"🎬 Extracting {num_frames} frames from {input_video}")
    print(f"⏱️  Video duration: {duration:.2f}s")
    
    # Create output directory
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created directory: {output_dir}")
    
    # Calculate time intervals
    if num_frames == 1:
        times = [duration / 2]  # Middle frame
    else:
        times = [i * duration / (num_frames - 1) for i in range(num_frames)]
    
    extracted_files = []
    
    for i, time_seconds in enumerate(times):
        # Generate filename
        name, _ = os.path.splitext(os.path.basename(input_video))
        output_image = os.path.join(output_dir, f"{name}_frame_{i+1:02d}_{time_seconds:.1f}s.{image_format.lower()}")
        
        print(f"\n📸 Extracting frame {i+1}/{num_frames} at {time_seconds:.1f}s...")
        
        if extract_frame_at_time(input_video, time_seconds, output_image, image_format):
            extracted_files.append(output_image)
        else:
            print(f"⚠️  Failed to extract frame {i+1}")
    
    print(f"\n📊 Extraction Summary:")
    print(f"✅ Successfully extracted: {len(extracted_files)} frames")
    print(f"📁 Saved in: {output_dir}")
    
    return extracted_files

def main():
    parser = argparse.ArgumentParser(description='Extract frames from videos')
    parser.add_argument('input', help='Input video file path')
    parser.add_argument('-o', '--output', help='Output image file path (optional)')
    parser.add_argument('--format', choices=['jpg', 'png', 'bmp', 'tiff'], default='jpg',
                        help='Image format (default: jpg)')
    
    # Create mutually exclusive group for different extraction modes
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--last', action='store_true', help='Extract last frame')
    group.add_argument('--first', action='store_true', help='Extract first frame')
    group.add_argument('--time', type=float, help='Extract frame at specific time (seconds)')
    group.add_argument('--multiple', type=int, help='Extract multiple frames (specify number)')
    
    parser.add_argument('--output-dir', default='extracted_frames',
                        help='Output directory for multiple frames (default: extracted_frames)')
    
    args = parser.parse_args()
    
    success = False
    
    if args.last:
        success = extract_last_frame(args.input, args.output, args.format)
    elif args.first:
        success = extract_first_frame(args.input, args.output, args.format)
    elif args.time is not None:
        success = extract_frame_at_time(args.input, args.time, args.output, args.format)
    elif args.multiple:
        extracted_files = extract_multiple_frames(args.input, args.multiple, args.output_dir, args.format)
        success = len(extracted_files) > 0
        if success:
            print(f"\n🎉 Extracted {len(extracted_files)} frames successfully!")
    
    if success:
        print("\n🎬 Frame extraction completed successfully!")
    else:
        print("\n❌ Frame extraction failed!")
        exit(1)

if __name__ == "__main__":
    main()