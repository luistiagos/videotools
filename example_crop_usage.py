"""
Example usage of the crop_video function
Demonstrates various ways to crop videos by percentage and time
"""

from crop_video import crop_video, crop_video_by_time, batch_crop_videos
import os

def example_crop_usage():
    """
    Examples of how to use the crop_video functions
    """
    
    print("✂️  Video Cropper Examples")
    print("=" * 50)
    
    # Find available videos
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    if not available_videos:
        print("❌ No video files found in current directory")
        return
    
    print(f"📁 Found {len(available_videos)} video files:")
    for i, video in enumerate(available_videos, 1):
        size = os.path.getsize(video) / (1024 * 1024)  # MB
        print(f"   {i}. {video} ({size:.1f} MB)")
    
    base_video = available_videos[0]
    print(f"\n🎯 Using '{base_video}' for demonstrations")
    
    print("\n" + "="*50)
    
    # Example 1: Basic percentage cropping (middle 50%)
    print("\n1️⃣ Example 1: Extract middle 50% of video")
    print("Cropping from 25% to 75% of the video duration")
    
    output1 = "example1_middle_50_percent.mp4"
    result1 = crop_video(base_video, output1, 25, 75)
    
    if result1:
        print(f"✅ Example 1 completed: {output1}")
    else:
        print("❌ Example 1 failed")
    
    print("\n" + "="*50)
    
    # Example 2: First quarter of video
    print("\n2️⃣ Example 2: Extract first quarter (0% to 25%)")
    
    output2 = "example2_first_quarter.mp4"
    result2 = crop_video(base_video, output2, 0, 25)
    
    if result2:
        print(f"✅ Example 2 completed: {output2}")
    else:
        print("❌ Example 2 failed")
    
    print("\n" + "="*50)
    
    # Example 3: Last 30% of video
    print("\n3️⃣ Example 3: Extract last 30% of video")
    
    output3 = "example3_last_30_percent.mp4"
    result3 = crop_video(base_video, output3, 70, 100)
    
    if result3:
        print(f"✅ Example 3 completed: {output3}")
    else:
        print("❌ Example 3 failed")
    
    print("\n" + "="*50)
    
    # Example 4: Crop from start to specific percentage
    print("\n4️⃣ Example 4: From start to 60% (using default end)")
    
    output4 = "example4_start_to_60.mp4"
    result4 = crop_video(base_video, output4, 0, 60)
    
    if result4:
        print(f"✅ Example 4 completed: {output4}")
    else:
        print("❌ Example 4 failed")
    
    print("\n" + "="*50)
    
    # Example 5: Time-based cropping
    print("\n5️⃣ Example 5: Time-based cropping (first 3 seconds)")
    
    output5 = "example5_first_3_seconds.mp4"
    result5 = crop_video_by_time(base_video, output5, 0, 3)
    
    if result5:
        print(f"✅ Example 5 completed: {output5}")
    else:
        print("❌ Example 5 failed")
    
    print("\n" + "="*50)
    
    # Example 6: Batch cropping
    if len(available_videos) >= 2:
        print("\n6️⃣ Example 6: Batch crop multiple videos (middle 40%)")
        
        batch_videos = available_videos[:3]  # Use up to 3 videos
        successful_crops = batch_crop_videos(batch_videos, 30, 70, "batch_cropped_examples")
        
        if successful_crops:
            print(f"✅ Example 6 completed: {len(successful_crops)} videos cropped")
        else:
            print("❌ Example 6 failed")
    else:
        print("\n6️⃣ Example 6: Skipped (need at least 2 videos for batch demo)")
    
    print("\n🎉 All examples completed!")
    print("\n📁 Check your directory for the following output files:")
    
    output_files = [
        "example1_middle_50_percent.mp4",
        "example2_first_quarter.mp4",
        "example3_last_30_percent.mp4",
        "example4_start_to_60.mp4",
        "example5_first_3_seconds.mp4"
    ]
    
    for file in output_files:
        if os.path.exists(file):
            size = os.path.getsize(file) / (1024 * 1024)  # MB
            print(f"   ✅ {file} ({size:.1f} MB)")
    
    # Check batch cropped directory
    batch_dir = "batch_cropped_examples"
    if os.path.exists(batch_dir):
        batch_files = [f for f in os.listdir(batch_dir) if f.endswith('.mp4')]
        if batch_files:
            print(f"\n📁 Batch cropped files in '{batch_dir}':")
            for file in batch_files:
                file_path = os.path.join(batch_dir, file)
                size = os.path.getsize(file_path) / (1024 * 1024)  # MB
                print(f"   ✅ {file} ({size:.1f} MB)")

def quick_crop_demo():
    """
    Quick demo function for immediate testing
    """
    print("🚀 Quick Crop Demo")
    print("=" * 30)
    
    # Find available videos
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    if not available_videos:
        print("❌ No video files found for demo")
        return False
    
    test_video = available_videos[0]
    print(f"📹 Using: {test_video}")
    
    # Quick crop: middle 30% of video
    output_file = "quick_crop_demo.mp4"
    print(f"✂️  Extracting middle 30% (35% to 65%)...")
    
    result = crop_video(test_video, output_file, 35, 65)
    
    if result:
        print(f"✅ Quick demo completed: {output_file}")
        output_size = os.path.getsize(output_file) / (1024 * 1024)
        print(f"📊 Output size: {output_size:.1f} MB")
        return True
    else:
        print("❌ Quick demo failed")
        return False

def interactive_crop():
    """
    Interactive function to let user choose video and crop parameters
    """
    print("🎮 Interactive Video Cropper")
    print("=" * 35)
    
    # List available videos
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    if not available_videos:
        print("❌ No video files found for cropping")
        return False
    
    print(f"📁 Available videos ({len(available_videos)} files):")
    for i, video in enumerate(available_videos, 1):
        size = os.path.getsize(video) / (1024 * 1024)  # MB
        print(f"   {i}. {video} ({size:.1f} MB)")
    
    try:
        # Select video
        choice = int(input(f"\nChoose a video (1-{len(available_videos)}): ")) - 1
        
        if not (0 <= choice < len(available_videos)):
            print("❌ Invalid choice")
            return False
        
        selected_video = available_videos[choice]
        print(f"✅ Selected: {selected_video}")
        
        # Choose cropping method
        print(f"\nChoose cropping method:")
        print("1. Percentage-based (0-100%)")
        print("2. Time-based (seconds)")
        
        method = input("Enter method (1 or 2): ").strip()
        
        if method == "1":
            # Percentage-based
            start_percent = float(input("Enter start percentage (0-100): "))
            end_percent = float(input("Enter end percentage (0-100): "))
            
            output_name = input("Enter output filename (or press Enter for auto): ").strip()
            if not output_name:
                name, ext = os.path.splitext(selected_video)
                output_name = f"{name}_cropped_{start_percent}-{end_percent}{ext}"
            
            if not output_name.endswith('.mp4'):
                output_name += '.mp4'
            
            print(f"\n✂️  Cropping {selected_video} from {start_percent}% to {end_percent}%...")
            result = crop_video(selected_video, output_name, start_percent, end_percent)
            
        elif method == "2":
            # Time-based
            start_time = float(input("Enter start time in seconds: "))
            end_time_input = input("Enter end time in seconds (or press Enter for video end): ").strip()
            end_time = float(end_time_input) if end_time_input else None
            
            output_name = input("Enter output filename (or press Enter for auto): ").strip()
            if not output_name:
                name, ext = os.path.splitext(selected_video)
                end_str = f"{end_time}s" if end_time else "end"
                output_name = f"{name}_cropped_{start_time}s-{end_str}{ext}"
            
            if not output_name.endswith('.mp4'):
                output_name += '.mp4'
            
            print(f"\n✂️  Cropping {selected_video} from {start_time}s to {end_time or 'end'}...")
            result = crop_video_by_time(selected_video, output_name, start_time, end_time)
            
        else:
            print("❌ Invalid method choice")
            return False
        
        if result:
            print(f"✅ Interactive cropping completed: {output_name}")
            return True
        else:
            print("❌ Interactive cropping failed")
            return False
            
    except (ValueError, KeyboardInterrupt):
        print("\n❌ Invalid input or cancelled by user")
        return False

def preset_crops():
    """
    Apply common preset crops to a video
    """
    print("🎯 Preset Video Crops")
    print("=" * 25)
    
    # Find available videos
    available_videos = []
    for file in os.listdir('.'):
        if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
            available_videos.append(file)
    
    if not available_videos:
        print("❌ No video files found")
        return False
    
    test_video = available_videos[0]
    print(f"📹 Applying presets to: {test_video}")
    
    presets = [
        ("First Third", 0, 33.33, "preset_first_third.mp4"),
        ("Middle Third", 33.33, 66.67, "preset_middle_third.mp4"),
        ("Last Third", 66.67, 100, "preset_last_third.mp4"),
        ("First Half", 0, 50, "preset_first_half.mp4"),
        ("Second Half", 50, 100, "preset_second_half.mp4"),
        ("Core 60%", 20, 80, "preset_core_60_percent.mp4")
    ]
    
    successful_presets = []
    
    for name, start, end, output in presets:
        print(f"\n✂️  Creating {name} ({start}% to {end}%)...")
        
        if crop_video(test_video, output, start, end):
            successful_presets.append((name, output))
            print(f"   ✅ Created: {output}")
        else:
            print(f"   ❌ Failed: {name}")
    
    print(f"\n📊 Preset Summary:")
    print(f"✅ Successful: {len(successful_presets)} presets")
    
    if successful_presets:
        print(f"\n📁 Created preset files:")
        for name, output in successful_presets:
            size = os.path.getsize(output) / (1024 * 1024)  # MB
            print(f"   📹 {name}: {output} ({size:.1f} MB)")
    
    return len(successful_presets) > 0

if __name__ == "__main__":
    print("✂️  Video Cropper Examples & Demos")
    print("Choose an option:")
    print("1. Run all examples")
    print("2. Quick demo")
    print("3. Interactive cropper")
    print("4. Apply preset crops")
    print("5. Exit")
    
    try:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            example_crop_usage()
        elif choice == "2":
            quick_crop_demo()
        elif choice == "3":
            interactive_crop()
        elif choice == "4":
            preset_crops()
        elif choice == "5":
            print("👋 Goodbye!")
        else:
            print("🔄 Invalid choice, running quick demo by default...")
            quick_crop_demo()
            
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Running quick demo as fallback...")
        quick_crop_demo()