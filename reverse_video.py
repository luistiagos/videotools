import cv2
import os
import argparse
from tqdm import tqdm
import sys

def reverse_video(input_path, output_path=None, fps=None):
    """
    Reverse a video by reading all frames and writing them in reverse order.
    
    Args:
        input_path (str): Path to the input video file
        output_path (str): Path to the output video file (optional)
        fps (float): Frame rate for output video (optional, uses input fps if not specified)
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    # Check if input file exists
    if not os.path.exists(input_path):
        print(f"❌ Error: Input file '{input_path}' not found.")
        return False
    
    # Open the input video
    cap = cv2.VideoCapture(input_path)
    
    if not cap.isOpened():
        print(f"❌ Error: Could not open video file '{input_path}'")
        return False
    
    # Get video properties
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    original_fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    # Use input fps if not specified
    if fps is None:
        fps = original_fps
    
    # Generate output filename if not provided
    if output_path is None:
        name, ext = os.path.splitext(input_path)
        output_path = f"{name}_reversed{ext}"
    
    print("🎬 Video Reversal Information:")
    print(f"📁 Input video: {input_path}")
    print(f"💾 Output video: {output_path}")
    print(f"🎞️  Total frames: {total_frames}")
    print(f"⚡ Original FPS: {original_fps:.2f}")
    print(f"⚡ Output FPS: {fps:.2f}")
    print(f"📺 Resolution: {width}x{height}")
    
    # Calculate estimated memory usage
    estimated_memory_mb = (width * height * 3 * total_frames) / (1024 * 1024)
    print(f"💾 Estimated memory usage: {estimated_memory_mb:.1f} MB")
    
    if estimated_memory_mb > 2000:  # More than 2GB
        response = input("⚠️  This video will use significant memory. Continue? (y/n): ")
        if response.lower() != 'y':
            print("Operation cancelled by user.")
            cap.release()
            return False
    
    # Read all frames into memory
    print("\n🔄 Reading frames...")
    frames = []
    
    with tqdm(total=total_frames, desc="Loading frames", unit="frame") as pbar:
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            frames.append(frame)
            pbar.update(1)
    
    cap.release()
    
    if len(frames) == 0:
        print("❌ Error: No frames could be read from the video.")
        return False
    
    print(f"✅ Successfully loaded {len(frames)} frames")
    
    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    if not out.isOpened():
        print(f"❌ Error: Could not create output video file '{output_path}'")
        return False
    
    # Write frames in reverse order
    print(f"\n🔄 Writing reversed video...")
    
    with tqdm(total=len(frames), desc="Writing frames", unit="frame") as pbar:
        for frame in reversed(frames):
            out.write(frame)
            pbar.update(1)
    
    # Release everything
    out.release()
    
    print(f"\n✅ Video successfully reversed and saved as: {output_path}")
    
    # Show file size information
    if os.path.exists(output_path):
        output_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
        input_size = os.path.getsize(input_path) / (1024 * 1024)  # MB
        print(f"📊 Input file size: {input_size:.1f} MB")
        print(f"📊 Output file size: {output_size:.1f} MB")
    
    return True

def batch_reverse_videos(directory_path, output_dir=None):
    """
    Reverse all video files in a directory.
    
    Args:
        directory_path (str): Path to directory containing videos
        output_dir (str): Output directory (optional)
    
    Returns:
        list: List of successfully processed files
    """
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm']
    
    if not os.path.exists(directory_path):
        print(f"❌ Directory '{directory_path}' not found.")
        return []
    
    # Find all video files
    video_files = []
    for file in os.listdir(directory_path):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            video_files.append(os.path.join(directory_path, file))
    
    if not video_files:
        print(f"❌ No video files found in '{directory_path}'")
        return []
    
    print(f"🎬 Found {len(video_files)} video files to process")
    
    successful_files = []
    
    for i, video_file in enumerate(video_files, 1):
        print(f"\n{'='*50}")
        print(f"Processing video {i}/{len(video_files)}: {os.path.basename(video_file)}")
        print(f"{'='*50}")
        
        # Determine output path
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)
            filename = os.path.basename(video_file)
            name, ext = os.path.splitext(filename)
            output_path = os.path.join(output_dir, f"{name}_reversed{ext}")
        else:
            output_path = None
        
        # Process the video
        if reverse_video(video_file, output_path):
            successful_files.append(video_file)
        else:
            print(f"❌ Failed to process: {video_file}")
    
    print(f"\n🎉 Batch processing complete!")
    print(f"✅ Successfully processed: {len(successful_files)}/{len(video_files)} files")
    
    return successful_files

def main():
    parser = argparse.ArgumentParser(
        description='Reverse video files - Play videos backwards!',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python reverse_video.py video.mp4
  python reverse_video.py video.mp4 -o reversed.mp4
  python reverse_video.py video.mp4 --fps 30
  python reverse_video.py --batch ./videos --output ./reversed_videos
        """)
    
    parser.add_argument('input', nargs='?', help='Input video file path')
    parser.add_argument('-o', '--output', help='Output video file path (optional)')
    parser.add_argument('--fps', type=float, help='Output video FPS (optional, uses input FPS if not specified)')
    parser.add_argument('--batch', help='Process all videos in a directory')
    parser.add_argument('--output-dir', help='Output directory for batch processing')
    
    args = parser.parse_args()
    
    # Check if batch processing
    if args.batch:
        print("🎬 Starting batch video reversal...")
        successful_files = batch_reverse_videos(args.batch, args.output_dir)
        if successful_files:
            print(f"\n🎉 Batch processing completed successfully!")
            exit(0)
        else:
            print(f"\n❌ Batch processing failed!")
            exit(1)
    
    # Single file processing
    if not args.input:
        parser.print_help()
        exit(1)
    
    print("🎬 Starting video reversal...")
    
    # Reverse the video
    success = reverse_video(args.input, args.output, args.fps)
    
    if success:
        print("\n🎉 Video reversal completed successfully!")
        print("🎬 Your reversed video is ready to watch!")
    else:
        print("\n❌ Video reversal failed!")
        exit(1)

if __name__ == "__main__":
    main()