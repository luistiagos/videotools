import cv2
import os
import argparse
import numpy as np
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

def resize_frame(frame, target_width, target_height):
    """
    Resize a frame to target dimensions.
    
    Args:
        frame: Input frame
        target_width (int): Target width
        target_height (int): Target height
    
    Returns:
        Resized frame
    """
    return cv2.resize(frame, (target_width, target_height))

def resize_with_padding(frame, target_width, target_height):
    """
    Resize frame with padding to maintain aspect ratio.
    """
    h, w = frame.shape[:2]
    aspect_ratio = w / h
    target_aspect_ratio = target_width / target_height
    
    if aspect_ratio > target_aspect_ratio:
        # Frame is wider - fit to width
        new_width = target_width
        new_height = int(target_width / aspect_ratio)
    else:
        # Frame is taller - fit to height
        new_height = target_height
        new_width = int(target_height * aspect_ratio)
    
    resized = cv2.resize(frame, (new_width, new_height))
    
    # Create padded frame
    padded = np.zeros((target_height, target_width, 3), dtype=np.uint8)
    y_offset = (target_height - new_height) // 2
    x_offset = (target_width - new_width) // 2
    padded[y_offset:y_offset + new_height, x_offset:x_offset + new_width] = resized
    
    return padded

def crop_to_fit(frame, target_width, target_height):
    """
    Crop frame to fit target resolution.
    """
    h, w = frame.shape[:2]
    
    # Calculate crop area
    start_x = max(0, (w - target_width) // 2)
    start_y = max(0, (h - target_height) // 2)
    end_x = min(w, start_x + target_width)
    end_y = min(h, start_y + target_height)
    
    cropped = frame[start_y:end_y, start_x:end_x]
    
    # Resize if needed
    if cropped.shape[1] != target_width or cropped.shape[0] != target_height:
        cropped = cv2.resize(cropped, (target_width, target_height))
    
    return cropped

def combine_videos(video_files, output_path=None, target_fps=None, target_resolution=None, resize_method='stretch'):
    """
    Combine multiple videos into one by concatenating them sequentially.
    
    Args:
        video_files (list): List of video file paths
        output_path (str): Output video file path (optional)
        target_fps (float): Target FPS for output video (optional)
        target_resolution (tuple): Target resolution as (width, height) (optional)
        resize_method (str): How to handle different resolutions ('stretch', 'pad', 'crop')
    
    Returns:
        bool: True if successful, False otherwise
    """
    
    if len(video_files) < 2:
        print("❌ Error: At least 2 video files are required for combining.")
        return False
    
    # Check if all input files exist
    missing_files = []
    for video_file in video_files:
        if not os.path.exists(video_file):
            missing_files.append(video_file)
    
    if missing_files:
        print(f"❌ Error: The following video files were not found:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    
    print("🎬 Starting video combination...")
    print(f"📁 Input videos: {len(video_files)} files")
    
    # Get information about all videos
    video_infos = []
    total_duration = 0
    total_frames = 0
    
    print("\n📊 Analyzing input videos...")
    for i, video_file in enumerate(video_files):
        info = get_video_info(video_file)
        if info is None:
            print(f"❌ Error: Could not read video file '{video_file}'")
            return False
        
        video_infos.append(info)
        total_duration += info['duration']
        total_frames += info['frame_count']
        
        file_size = os.path.getsize(video_file) / (1024 * 1024)  # MB
        print(f"   {i+1}. {os.path.basename(video_file)}")
        print(f"      📺 Resolution: {info['width']}x{info['height']}")
        print(f"      ⚡ FPS: {info['fps']:.2f}")
        print(f"      🎞️  Frames: {info['frame_count']}")
        print(f"      ⏱️  Duration: {info['duration']:.2f}s")
        print(f"      💾 Size: {file_size:.1f} MB")
    
    # Determine output parameters
    if target_resolution is None:
        # Use the resolution of the first video
        target_width = video_infos[0]['width']
        target_height = video_infos[0]['height']
    else:
        target_width, target_height = target_resolution
    
    if target_fps is None:
        # Use the FPS of the first video
        target_fps = video_infos[0]['fps']
    
    # Generate output filename if not provided
    if output_path is None:
        output_path = "combined_video.mp4"
    
    print(f"\n🎯 Output Configuration:")
    print(f"💾 Output file: {output_path}")
    print(f"📺 Target resolution: {target_width}x{target_height}")
    print(f"⚡ Target FPS: {target_fps:.2f}")
    print(f"🎞️  Total frames: {total_frames}")
    print(f"⏱️  Total duration: {total_duration:.2f}s")
    
    # Check if resolution adjustment is needed
    resolution_mismatch = any(
        info['width'] != target_width or info['height'] != target_height 
        for info in video_infos
    )
    
    if resolution_mismatch:
        print(f"⚠️  Resolution differences detected. Using '{resize_method}' method.")
    
    # Create VideoWriter
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, target_fps, (target_width, target_height))
    
    if not out.isOpened():
        print(f"❌ Error: Could not create output video file '{output_path}'")
        return False
    
    # Process each video
    print(f"\n🔄 Combining videos...")
    
    with tqdm(total=total_frames, desc="Processing frames", unit="frame") as pbar:
        for i, video_file in enumerate(video_files):
            cap = cv2.VideoCapture(video_file)
            
            print(f"\n📹 Processing video {i+1}/{len(video_files)}: {os.path.basename(video_file)}")
            
            frame_count = 0
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Resize frame if necessary
                if frame.shape[1] != target_width or frame.shape[0] != target_height:
                    if resize_method == 'stretch':
                        frame = resize_frame(frame, target_width, target_height)
                    elif resize_method == 'pad':
                        frame = resize_with_padding(frame, target_width, target_height)
                    elif resize_method == 'crop':
                        frame = crop_to_fit(frame, target_width, target_height)
                
                out.write(frame)
                pbar.update(1)
                frame_count += 1
            
            cap.release()
            print(f"      ✅ Processed {frame_count} frames")
    
    out.release()
    
    # Get output file size
    output_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
    
    print(f"\n✅ Video combination completed successfully!")
    print(f"💾 Output file: {output_path}")
    print(f"📊 Output size: {output_size:.1f} MB")
    print(f"🎉 Combined {len(video_files)} videos into one!")
    
    return True

def main():
    parser = argparse.ArgumentParser(description='Combine multiple videos into one')
    parser.add_argument('videos', nargs='+', help='Input video files (2 or more)')
    parser.add_argument('-o', '--output', help='Output video file path (default: combined_video.mp4)')
    parser.add_argument('--fps', type=float, help='Target FPS for output video')
    parser.add_argument('--resolution', help='Target resolution as WIDTHxHEIGHT (e.g., 1920x1080)')
    parser.add_argument('--resize-method', choices=['stretch', 'pad', 'crop'], default='stretch',
                        help='How to handle different resolutions (default: stretch)')
    
    args = parser.parse_args()
    
    # Parse resolution
    target_resolution = None
    if args.resolution:
        try:
            width, height = map(int, args.resolution.split('x'))
            target_resolution = (width, height)
        except ValueError:
            print("❌ Error: Invalid resolution format. Use WIDTHxHEIGHT (e.g., 1920x1080)")
            exit(1)
    
    # Combine videos
    success = combine_videos(
        args.videos, 
        args.output, 
        args.fps, 
        target_resolution, 
        args.resize_method
    )
    
    if success:
        print("\n🎬 Video combination completed successfully!")
    else:
        print("\n❌ Video combination failed!")
        exit(1)

if __name__ == "__main__":
    main()