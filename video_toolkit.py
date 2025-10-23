"""
Video Processing Suite - Simple API
Easy-to-use functions for video reversal and combination
"""

from reverse_video import reverse_video
from combine_videos import combine_videos
from crop_video import crop_video, crop_video_by_time, batch_crop_videos
from extract_frames import extract_last_frame, extract_first_frame, extract_frame_at_time, extract_multiple_frames
import os

def process_extract_last_frame(input_video, output_image=None, image_format='jpg'):
    """
    Simple function to extract the last frame of a video.
    
    Args:
        input_video (str): Path to input video
        output_image (str, optional): Path to output image
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        bool: True if successful
    """
    return extract_last_frame(input_video, output_image, image_format)

def process_extract_first_frame(input_video, output_image=None, image_format='jpg'):
    """
    Simple function to extract the first frame of a video.
    
    Args:
        input_video (str): Path to input video
        output_image (str, optional): Path to output image
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        bool: True if successful
    """
    return extract_first_frame(input_video, output_image, image_format)

def process_extract_frame_at_time(input_video, time_seconds, output_image=None, image_format='jpg'):
    """
    Simple function to extract a frame at specific time.
    
    Args:
        input_video (str): Path to input video
        time_seconds (float): Time in seconds
        output_image (str, optional): Path to output image
        image_format (str): Image format ('jpg', 'png', 'bmp', 'tiff')
    
    Returns:
        bool: True if successful
    """
    return extract_frame_at_time(input_video, time_seconds, output_image, image_format)

def process_video_crop(input_video, output_video, start_percent, end_percent=100):
    """
    Simple function to crop a video by percentage.
    
    Args:
        input_video (str): Path to input video
        output_video (str): Path to output video
        start_percent (float): Start percentage (0-100)
        end_percent (float): End percentage (0-100)
    
    Returns:
        bool: True if successful
    """
    return crop_video(input_video, output_video, start_percent, end_percent)

def process_video_crop_time(input_video, output_video, start_seconds, end_seconds=None):
    """
    Simple function to crop a video by time.
    
    Args:
        input_video (str): Path to input video
        output_video (str): Path to output video
        start_seconds (float): Start time in seconds
        end_seconds (float, optional): End time in seconds
    
    Returns:
        bool: True if successful
    """
    return crop_video_by_time(input_video, output_video, start_seconds, end_seconds)

def process_video_reverse(input_video, output_video=None, fps=None):
    """
    Simple function to reverse a video.
    
    Args:
        input_video (str): Path to input video
        output_video (str, optional): Path to output video  
        fps (float, optional): Target FPS
    
    Returns:
        bool: True if successful
    """
    return reverse_video(input_video, output_video, fps)

def process_video_combine(video_list, output_video=None, fps=None, resolution=None, resize_method='stretch'):
    """
    Simple function to combine multiple videos.
    
    Args:
        video_list (list): List of video file paths
        output_video (str, optional): Output video path
        fps (float, optional): Target FPS
        resolution (tuple, optional): Target resolution as (width, height)
        resize_method (str): 'stretch', 'pad', or 'crop'
    
    Returns:
        bool: True if successful
    """
    return combine_videos(video_list, output_video, fps, resolution, resize_method)

def create_reverse_loop(input_video, output_video=None):
    """
    Create a seamless loop by combining a video with its reverse.
    
    Args:
        input_video (str): Path to input video
        output_video (str, optional): Path to output video
    
    Returns:
        bool: True if successful
    """
    # First reverse the video
    name, ext = os.path.splitext(input_video)
    temp_reversed = f"{name}_temp_reversed{ext}"
    
    print("🔄 Step 1: Creating reversed version...")
    if not reverse_video(input_video, temp_reversed):
        return False
    
    # Then combine original with reversed
    if output_video is None:
        output_video = f"{name}_loop{ext}"
    
    print("🔄 Step 2: Combining videos for seamless loop...")
    success = combine_videos([input_video, temp_reversed], output_video)
    
    # Clean up temporary file
    if os.path.exists(temp_reversed):
        os.remove(temp_reversed)
        print("🧹 Cleaned up temporary files")
    
    if success:
        print(f"✅ Seamless loop created: {output_video}")
    
    return success

def create_highlight_reel(video_list, highlight_segments, output_video=None):
    """
    Create a highlight reel by extracting specific segments from videos.
    
    Args:
        video_list (list): List of video file paths
        highlight_segments (list): List of tuples (start_percent, end_percent) for each video
        output_video (str, optional): Output video path
    
    Returns:
        bool: True if successful
    """
    if len(video_list) != len(highlight_segments):
        print("❌ Error: Number of videos must match number of highlight segments")
        return False
    
    if output_video is None:
        output_video = "highlight_reel.mp4"
    
    print("🎬 Creating highlight reel...")
    
    # Create temporary cropped videos
    temp_files = []
    
    for i, (video, (start, end)) in enumerate(zip(video_list, highlight_segments)):
        temp_output = f"temp_highlight_{i}.mp4"
        print(f"✂️  Extracting highlight {i+1}: {start}% to {end}% from {os.path.basename(video)}")
        
        if crop_video(video, temp_output, start, end):
            temp_files.append(temp_output)
        else:
            print(f"❌ Failed to create highlight from {video}")
            # Clean up any created temp files
            for temp_file in temp_files:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
            return False
    
    # Combine all highlights
    print("🎞️  Combining highlights...")
    success = combine_videos(temp_files, output_video)
    
    # Clean up temporary files
    for temp_file in temp_files:
        if os.path.exists(temp_file):
            os.remove(temp_file)
    
    if success:
        print(f"✅ Highlight reel created: {output_video}")
    else:
        print("❌ Failed to combine highlights")
    
    return success

def create_trailer(input_video, output_video=None, num_clips=5, clip_duration_percent=3):
    """
    Create a trailer by extracting short clips evenly distributed throughout the video.
    
    Args:
        input_video (str): Path to input video
        output_video (str, optional): Output video path
        num_clips (int): Number of clips to extract
        clip_duration_percent (float): Duration of each clip as percentage of total video
    
    Returns:
        bool: True if successful
    """
    if output_video is None:
        name, ext = os.path.splitext(input_video)
        output_video = f"{name}_trailer{ext}"
    
    print(f"🎬 Creating trailer with {num_clips} clips from {input_video}")
    
    # Calculate clip positions
    step = 100 / (num_clips + 1)  # Evenly distribute clips
    highlight_segments = []
    
    for i in range(num_clips):
        start = (i + 1) * step - (clip_duration_percent / 2)
        end = start + clip_duration_percent
        
        # Ensure we don't go beyond video bounds
        start = max(0, start)
        end = min(100, end)
        
        highlight_segments.append((start, end))
        print(f"   Clip {i+1}: {start:.1f}% to {end:.1f}%")
    
    # Create the trailer using highlight reel function
    video_list = [input_video] * num_clips
    return create_highlight_reel(video_list, highlight_segments, output_video)

def create_before_after(original_video, modified_video, output_video=None):
    """
    Create a before/after comparison video.
    
    Args:
        original_video (str): Path to original video
        modified_video (str): Path to modified video  
        output_video (str, optional): Path to output video
    
    Returns:
        bool: True if successful
    """
    if output_video is None:
        name, ext = os.path.splitext(original_video)
        output_video = f"{name}_before_after{ext}"
    
    print("🎬 Creating before/after comparison video...")
    success = combine_videos([original_video, modified_video], output_video)
    
    if success:
        print(f"✅ Before/after video created: {output_video}")
    
    return success

def create_story_sequence(video_list, output_video=None, chapter_titles=None):
    """
    Create a story sequence from multiple videos.
    
    Args:
        video_list (list): List of video file paths
        output_video (str, optional): Path to output video
        chapter_titles (list, optional): List of chapter titles
    
    Returns:
        bool: True if successful
    """
    if len(video_list) < 2:
        print("❌ Need at least 2 videos for a story sequence")
        return False
    
    if output_video is None:
        output_video = "story_sequence.mp4"
    
    print("📖 Creating story sequence...")
    if chapter_titles:
        print("📝 Chapters:")
        for i, (video, title) in enumerate(zip(video_list, chapter_titles), 1):
            print(f"   Chapter {i}: {title} ({os.path.basename(video)})")
    else:
        print("📝 Videos in sequence:")
        for i, video in enumerate(video_list, 1):
            print(f"   Part {i}: {os.path.basename(video)}")
    
    success = combine_videos(video_list, output_video, target_fps=24.0)  # Cinematic FPS
    
    if success:
        print(f"✅ Story sequence created: {output_video}")
    
    return success

def batch_combine_by_pattern(pattern="*.mp4", output_video=None, sort_by="name"):
    """
    Combine all videos matching a pattern.
    
    Args:
        pattern (str): File pattern (e.g., "*.mp4", "video_*.avi")
        output_video (str, optional): Output video path
        sort_by (str): Sort order ("name", "date", "size")
    
    Returns:
        bool: True if successful
    """
    import glob
    
    video_files = glob.glob(pattern)
    
    if len(video_files) < 2:
        print(f"❌ Found {len(video_files)} files matching pattern '{pattern}'. Need at least 2.")
        return False
    
    # Sort files
    if sort_by == "date":
        video_files.sort(key=lambda x: os.path.getmtime(x))
    elif sort_by == "size":
        video_files.sort(key=lambda x: os.path.getsize(x))
    else:  # name
        video_files.sort()
    
    if output_video is None:
        output_video = f"batch_combined_{sort_by}.mp4"
    
    print(f"🎬 Batch combining {len(video_files)} videos (sorted by {sort_by}):")
    for i, video in enumerate(video_files, 1):
        size = os.path.getsize(video) / (1024 * 1024)  # MB
        print(f"   {i}. {os.path.basename(video)} ({size:.1f} MB)")
    
    success = combine_videos(video_files, output_video)
    
    if success:
        print(f"✅ Batch combination completed: {output_video}")
    
    return success

def quick_demo():
    """
    Quick demonstration of all features using available videos.
    """
    print("🚀 Video Processing Suite - Quick Demo")
    print("=" * 50)
    
    # Find available videos
    video_files = []
    for file in os.listdir('.'):
        if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
            video_files.append(file)
    
    if len(video_files) == 0:
        print("❌ No video files found in current directory")
        return False
    
    print(f"📁 Found {len(video_files)} video files:")
    for i, video in enumerate(video_files, 1):
        size = os.path.getsize(video) / (1024 * 1024)  # MB
        print(f"   {i}. {video} ({size:.1f} MB)")
    
    base_video = video_files[0]
    print(f"\n🎯 Using '{base_video}' for demonstration")
    
    # Demo 1: Simple reverse
    print(f"\n1️⃣ Demo 1: Reversing video")
    demo1_output = "toolkit_demo1_reversed.mp4"
    if process_video_reverse(base_video, demo1_output):
        print(f"   ✅ Created: {demo1_output}")
    
    # Demo 2: Seamless loop
    print(f"\n2️⃣ Demo 2: Creating seamless loop")
    demo2_output = "toolkit_demo2_seamless_loop.mp4"
    if create_reverse_loop(base_video, demo2_output):
        print(f"   ✅ Created: {demo2_output}")
    
    # Demo 3: Combine multiple
    if len(video_files) >= 2:
        print(f"\n3️⃣ Demo 3: Combining multiple videos")
        demo3_output = "toolkit_demo3_combined.mp4"
        if process_video_combine(video_files[:2], demo3_output):
            print(f"   ✅ Created: {demo3_output}")
    
    # Demo 4: Before/after if we have reversed version
    if os.path.exists(demo1_output):
        print(f"\n4️⃣ Demo 4: Before/after comparison")
        demo4_output = "toolkit_demo4_before_after.mp4"
        if create_before_after(base_video, demo1_output, demo4_output):
            print(f"   ✅ Created: {demo4_output}")
    
    # Demo 5: Story sequence if we have enough videos
    if len(video_files) >= 3:
        print(f"\n5️⃣ Demo 5: Story sequence")
        demo5_output = "toolkit_demo5_story.mp4"
        chapter_titles = [f"Chapter {i}" for i in range(1, len(video_files[:3]) + 1)]
        if create_story_sequence(video_files[:3], demo5_output, chapter_titles):
            print(f"   ✅ Created: {demo5_output}")
    
    # Demo 6: Video cropping
    print(f"\n6️⃣ Demo 6: Video cropping (middle 40%)")
    demo6_output = "toolkit_demo6_cropped.mp4"
    if process_video_crop(base_video, demo6_output, 30, 70):
        print(f"   ✅ Created: {demo6_output}")
    
    # Demo 7: Create trailer
    print(f"\n7️⃣ Demo 7: Creating trailer")
    demo7_output = "toolkit_demo7_trailer.mp4"
    if create_trailer(base_video, demo7_output, num_clips=3, clip_duration_percent=5):
        print(f"   ✅ Created: {demo7_output}")
    
    # Demo 8: Frame extraction
    print(f"\n8️⃣ Demo 8: Frame extraction (last frame)")
    demo8_output = "toolkit_demo8_last_frame.jpg"
    if process_extract_last_frame(base_video, demo8_output):
        print(f"   ✅ Created: {demo8_output}")
    
    # Demo 9: Multiple frame extraction
    print(f"\n9️⃣ Demo 9: Multiple frame extraction")
    demo9_files = extract_multiple_frames(base_video, 3, "toolkit_demo9_frames", "jpg")
    if demo9_files:
        print(f"   ✅ Created: {len(demo9_files)} frames")
    
    print(f"\n🎉 Demo completed! Check the toolkit_demo*.mp4 files.")
    
    # Show results
    demo_files = [f for f in os.listdir('.') if f.startswith('toolkit_demo') and f.endswith('.mp4')]
    if demo_files:
        print(f"\n📊 Demo results:")
        for file in sorted(demo_files):
            size = os.path.getsize(file) / (1024 * 1024)  # MB
            print(f"   📹 {file} ({size:.1f} MB)")
    
    return True

# Easy-to-remember function aliases
reverse = process_video_reverse
combine = process_video_combine
crop = process_video_crop
crop_time = process_video_crop_time
last_frame = process_extract_last_frame
first_frame = process_extract_first_frame
frame_at_time = process_extract_frame_at_time
loop = create_reverse_loop
before_after = create_before_after
story = create_story_sequence
batch = batch_combine_by_pattern
highlights = create_highlight_reel
trailer = create_trailer

if __name__ == "__main__":
    print("🎬 Video Processing Suite - Simple API")
    print("=" * 45)
    print("Available functions:")
    print("  🔄 reverse(video) - Reverse a video")
    print("  🎞️  combine([videos]) - Combine multiple videos")  
    print("  ✂️  crop(video, output, start%, end%) - Crop video by percentage")
    print("  ⏰ crop_time(video, output, start_sec, end_sec) - Crop video by time")
    print("  � last_frame(video, output, format) - Extract last frame")
    print("  📸 first_frame(video, output, format) - Extract first frame")
    print("  📸 frame_at_time(video, time, output, format) - Extract frame at time")
    print("  �🔁 loop(video) - Create seamless reverse loop")
    print("  📊 before_after(original, modified) - Create comparison")
    print("  📖 story([videos]) - Create story sequence")
    print("  🎬 highlights([videos], [segments]) - Create highlight reel")
    print("  🎪 trailer(video) - Create trailer with clips")
    print("  📦 batch(pattern) - Batch combine by pattern")
    print("  🚀 quick_demo() - Run demonstration")
    
    print(f"\n🚀 Running quick demo...")
    quick_demo()