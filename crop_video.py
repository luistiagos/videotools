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

def crop_video(input_video, output_video, start_percent, end_percent=100):
    """
    Crop a video based on percentage of duration.
    
    Args:
        input_video (str): Path to input video file
        output_video (str): Path to output video file
        start_percent (float): Start percentage (0-100)
        end_percent (float): End percentage (0-100), default is 100
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Validate input parameters
    if not os.path.exists(input_video):
        print(f"❌ Error: Input video file '{input_video}' not found.")
        return False
    
    if not (0 <= start_percent <= 100):
        print(f"❌ Error: Start percentage must be between 0 and 100. Got: {start_percent}")
        return False
    
    if not (0 <= end_percent <= 100):
        print(f"❌ Error: End percentage must be between 0 and 100. Got: {end_percent}")
        return False
    
    if start_percent >= end_percent:
        print(f"❌ Error: Start percentage ({start_percent}%) must be less than end percentage ({end_percent}%)")
        return False
    
    # Get video information
    print("🎬 Starting video cropping...")
    video_info = get_video_info(input_video)
    
    if video_info is None:
        print(f"❌ Error: Could not read video file '{input_video}'")
        return False
    
    total_frames = video_info['frame_count']
    fps = video_info['fps']
    width = video_info['width']
    height = video_info['height']
    total_duration = video_info['duration']
    
    # Calculate frame ranges
    start_frame = int(total_frames * start_percent / 100)
    end_frame = int(total_frames * end_percent / 100)
    crop_frames = end_frame - start_frame
    
    # Calculate time ranges
    start_time = start_frame / fps if fps > 0 else 0
    end_time = end_frame / fps if fps > 0 else 0
    crop_duration = end_time - start_time
    
    # Display cropping information
    input_size = os.path.getsize(input_video) / (1024 * 1024)  # MB
    
    print(f"\n🎯 Video Cropping Information:")
    print(f"📁 Input video: {input_video}")
    print(f"💾 Output video: {output_video}")
    print(f"📊 Input file size: {input_size:.1f} MB")
    print(f"📺 Resolution: {width}x{height}")
    print(f"⚡ FPS: {fps:.2f}")
    print(f"🎞️  Total frames: {total_frames}")
    print(f"⏱️  Total duration: {total_duration:.2f}s")
    print(f"\n✂️  Cropping Details:")
    print(f"📍 Start: {start_percent}% (frame {start_frame}, {start_time:.2f}s)")
    print(f"📍 End: {end_percent}% (frame {end_frame}, {end_time:.2f}s)")
    print(f"🎞️  Cropped frames: {crop_frames}")
    print(f"⏱️  Cropped duration: {crop_duration:.2f}s")
    print(f"📊 Keeping {(end_percent - start_percent):.1f}% of original video")
    
    if crop_frames <= 0:
        print("❌ Error: No frames to crop. Check your percentage values.")
        return False
    
    # Open input video
    cap = cv2.VideoCapture(input_video)
    
    if not cap.isOpened():
        print(f"❌ Error: Could not open input video '{input_video}'")
        return False
    
    # Set up video writer
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video, fourcc, fps, (width, height))
    
    if not out.isOpened():
        print(f"❌ Error: Could not create output video '{output_video}'")
        cap.release()
        return False
    
    # Set starting position
    cap.set(cv2.CAP_PROP_POS_FRAMES, start_frame)
    
    # Process frames
    print(f"\n🔄 Cropping video...")
    
    frames_written = 0
    current_frame = start_frame
    
    with tqdm(total=crop_frames, desc="Processing frames", unit="frame") as pbar:
        while current_frame < end_frame:
            ret, frame = cap.read()
            
            if not ret:
                print(f"⚠️  Warning: Could not read frame {current_frame}. Stopping.")
                break
            
            out.write(frame)
            frames_written += 1
            current_frame += 1
            pbar.update(1)
    
    # Clean up
    cap.release()
    out.release()
    
    # Verify output
    if not os.path.exists(output_video):
        print(f"❌ Error: Output video file was not created")
        return False
    
    output_size = os.path.getsize(output_video) / (1024 * 1024)  # MB
    size_reduction = ((input_size - output_size) / input_size) * 100
    
    print(f"\n✅ Video cropping completed successfully!")
    print(f"💾 Output file: {output_video}")
    print(f"📊 Output size: {output_size:.1f} MB")
    print(f"🎞️  Frames written: {frames_written}")
    print(f"📉 Size reduction: {size_reduction:.1f}%")
    print(f"🎉 Successfully cropped video from {start_percent}% to {end_percent}%!")
    
    return True

def crop_video_by_time(input_video, output_video, start_seconds, end_seconds=None):
    """
    Crop a video based on time in seconds.
    
    Args:
        input_video (str): Path to input video file
        output_video (str): Path to output video file
        start_seconds (float): Start time in seconds
        end_seconds (float): End time in seconds (optional, uses video end if not specified)
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Get video info to convert time to percentage
    video_info = get_video_info(input_video)
    
    if video_info is None:
        print(f"❌ Error: Could not read video file '{input_video}'")
        return False
    
    total_duration = video_info['duration']
    
    if end_seconds is None:
        end_seconds = total_duration
    
    # Validate time ranges
    if start_seconds < 0:
        print(f"❌ Error: Start time cannot be negative. Got: {start_seconds}s")
        return False
    
    if end_seconds > total_duration:
        print(f"⚠️  Warning: End time ({end_seconds}s) is beyond video duration ({total_duration:.2f}s). Using video end.")
        end_seconds = total_duration
    
    if start_seconds >= end_seconds:
        print(f"❌ Error: Start time ({start_seconds}s) must be less than end time ({end_seconds}s)")
        return False
    
    # Convert to percentages
    start_percent = (start_seconds / total_duration) * 100
    end_percent = (end_seconds / total_duration) * 100
    
    print(f"🔄 Converting time range to percentages:")
    print(f"   Start: {start_seconds}s → {start_percent:.1f}%")
    print(f"   End: {end_seconds}s → {end_percent:.1f}%")
    
    # Use the percentage-based crop function
    return crop_video(input_video, output_video, start_percent, end_percent)

def batch_crop_videos(video_files, start_percent, end_percent=100, output_dir="cropped_videos"):
    """
    Crop multiple videos with the same parameters.
    
    Args:
        video_files (list): List of video file paths
        start_percent (float): Start percentage (0-100)
        end_percent (float): End percentage (0-100)
        output_dir (str): Output directory for cropped videos
    
    Returns:
        list: List of successfully processed files
    """
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"📁 Created output directory: {output_dir}")
    
    successful_files = []
    failed_files = []
    
    print(f"🎬 Batch cropping {len(video_files)} videos...")
    print(f"✂️  Crop range: {start_percent}% to {end_percent}%")
    
    for i, video_file in enumerate(video_files, 1):
        print(f"\n📹 Processing {i}/{len(video_files)}: {os.path.basename(video_file)}")
        
        if not os.path.exists(video_file):
            print(f"⚠️  Skipping: File not found")
            failed_files.append(video_file)
            continue
        
        # Generate output filename
        name, ext = os.path.splitext(os.path.basename(video_file))
        output_file = os.path.join(output_dir, f"{name}_cropped_{start_percent}-{end_percent}{ext}")
        
        # Crop the video
        if crop_video(video_file, output_file, start_percent, end_percent):
            successful_files.append(output_file)
            print(f"✅ Successfully cropped: {os.path.basename(output_file)}")
        else:
            failed_files.append(video_file)
            print(f"❌ Failed to crop: {os.path.basename(video_file)}")
    
    print(f"\n📊 Batch cropping summary:")
    print(f"✅ Successful: {len(successful_files)} videos")
    print(f"❌ Failed: {len(failed_files)} videos")
    
    if successful_files:
        print(f"\n📁 Cropped videos saved in: {output_dir}")
        for file in successful_files:
            size = os.path.getsize(file) / (1024 * 1024)  # MB
            print(f"   📹 {os.path.basename(file)} ({size:.1f} MB)")
    
    return successful_files

def main():
    parser = argparse.ArgumentParser(description='Crop videos by percentage or time')
    parser.add_argument('input', help='Input video file path')
    parser.add_argument('output', help='Output video file path')
    
    # Create mutually exclusive group for percentage vs time-based cropping
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--percent', nargs='+', type=float, metavar=('START', 'END'), 
                      help='Crop by percentage: start_percent [end_percent]. Example: --percent 25 75')
    group.add_argument('--time', nargs='+', type=float, metavar=('START', 'END'),
                      help='Crop by time in seconds: start_seconds [end_seconds]. Example: --time 10 30')
    
    args = parser.parse_args()
    
    success = False
    
    if args.percent:
        start_percent = args.percent[0]
        end_percent = args.percent[1] if len(args.percent) > 1 else 100
        
        success = crop_video(args.input, args.output, start_percent, end_percent)
        
    elif args.time:
        start_seconds = args.time[0]
        end_seconds = args.time[1] if len(args.time) > 1 else None
        
        success = crop_video_by_time(args.input, args.output, start_seconds, end_seconds)
    
    if success:
        print("\n🎬 Video cropping completed successfully!")
    else:
        print("\n❌ Video cropping failed!")
        exit(1)

if __name__ == "__main__":
    main()