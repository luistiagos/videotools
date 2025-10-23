"""
Example usage of the extract_frames functions
Demonstrates various ways to extract frames from videos
"""

from extract_frames import extract_last_frame, extract_first_frame, extract_frame_at_time, extract_multiple_frames
import os

def example_frame_extraction():
    """
    Examples of how to use the frame extraction functions
    """
    
    print("📸 Frame Extraction Examples")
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
    
    # Example 1: Extract last frame
    print("\n1️⃣ Example 1: Extract last frame")
    
    result1 = extract_last_frame(base_video, "example1_last_frame.jpg", "jpg")
    
    if result1:
        print(f"✅ Example 1 completed: Last frame saved")
    else:
        print("❌ Example 1 failed")
    
    print("\n" + "="*50)
    
    # Example 2: Extract first frame
    print("\n2️⃣ Example 2: Extract first frame")
    
    result2 = extract_first_frame(base_video, "example2_first_frame.png", "png")
    
    if result2:
        print(f"✅ Example 2 completed: First frame saved")
    else:
        print("❌ Example 2 failed")
    
    print("\n" + "="*50)
    
    # Example 3: Extract frame at specific time
    print("\n3️⃣ Example 3: Extract frame at 5 seconds")
    
    result3 = extract_frame_at_time(base_video, 5.0, "example3_frame_at_5s.jpg", "jpg")
    
    if result3:
        print(f"✅ Example 3 completed: Frame at 5s saved")
    else:
        print("❌ Example 3 failed")
    
    print("\n" + "="*50)
    
    # Example 4: Extract multiple frames
    print("\n4️⃣ Example 4: Extract 5 frames evenly distributed")
    
    extracted_files = extract_multiple_frames(base_video, 5, "example4_multiple_frames", "jpg")
    
    if extracted_files:
        print(f"✅ Example 4 completed: {len(extracted_files)} frames extracted")
    else:
        print("❌ Example 4 failed")
    
    print("\n" + "="*50)
    
    # Example 5: Extract frames in different formats
    print("\n5️⃣ Example 5: Extract last frame in different formats")
    
    formats = ['jpg', 'png', 'bmp']
    successful_formats = []
    
    for fmt in formats:
        output_file = f"example5_last_frame.{fmt}"
        print(f"📸 Extracting as {fmt.upper()}...")
        
        if extract_last_frame(base_video, output_file, fmt):
            successful_formats.append(fmt)
            size = os.path.getsize(output_file) / 1024  # KB
            print(f"   ✅ {fmt.upper()}: {output_file} ({size:.1f} KB)")
        else:
            print(f"   ❌ Failed: {fmt.upper()}")
    
    print(f"✅ Example 5 completed: {len(successful_formats)} formats successful")
    
    print("\n" + "="*50)
    
    # Example 6: Extract frames from multiple videos
    if len(available_videos) >= 2:
        print("\n6️⃣ Example 6: Extract last frames from multiple videos")
        
        successful_extractions = 0
        
        for i, video in enumerate(available_videos[:3], 1):  # Use up to 3 videos
            output_file = f"example6_video{i}_last_frame.jpg"
            print(f"📸 Extracting from {os.path.basename(video)}...")
            
            if extract_last_frame(video, output_file, "jpg"):
                successful_extractions += 1
                print(f"   ✅ Extracted: {output_file}")
            else:
                print(f"   ❌ Failed: {video}")
        
        print(f"✅ Example 6 completed: {successful_extractions} extractions successful")
    else:
        print("\n6️⃣ Example 6: Skipped (need at least 2 videos)")
    
    print("\n🎉 All examples completed!")
    print("\n📁 Check your directory for the following output files:")
    
    # List all created files
    output_files = [
        "example1_last_frame.jpg",
        "example2_first_frame.png",
        "example3_frame_at_5s.jpg",
        "example5_last_frame.jpg",
        "example5_last_frame.png",
        "example5_last_frame.bmp"
    ]
    
    for file in output_files:
        if os.path.exists(file):
            size = os.path.getsize(file) / 1024  # KB
            print(f"   🖼️  {file} ({size:.1f} KB)")
    
    # Check multiple frames directory
    multi_dir = "example4_multiple_frames"
    if os.path.exists(multi_dir):
        multi_files = [f for f in os.listdir(multi_dir) if f.lower().endswith(('.jpg', '.png', '.bmp'))]
        if multi_files:
            print(f"\n📁 Multiple frames in '{multi_dir}':")
            for file in multi_files:
                file_path = os.path.join(multi_dir, file)
                size = os.path.getsize(file_path) / 1024  # KB
                print(f"   🖼️  {file} ({size:.1f} KB)")
    
    # Check individual video extractions
    for i in range(1, 4):
        file = f"example6_video{i}_last_frame.jpg"
        if os.path.exists(file):
            size = os.path.getsize(file) / 1024  # KB
            print(f"   🖼️  {file} ({size:.1f} KB)")

def quick_frame_demo():
    """
    Quick demo function for immediate testing
    """
    print("🚀 Quick Frame Extraction Demo")
    print("=" * 35)
    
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
    
    # Extract last frame
    print(f"📸 Extracting last frame...")
    result = extract_last_frame(test_video, "quick_demo_last_frame.jpg", "jpg")
    
    if result:
        print(f"✅ Quick demo completed: quick_demo_last_frame.jpg")
        output_size = os.path.getsize("quick_demo_last_frame.jpg") / 1024
        print(f"📊 Image size: {output_size:.1f} KB")
        return True
    else:
        print("❌ Quick demo failed")
        return False

def interactive_frame_extraction():
    """
    Interactive function to let user choose video and extraction options
    """
    print("🎮 Interactive Frame Extractor")
    print("=" * 35)
    
    # List available videos
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    if not available_videos:
        print("❌ No video files found for extraction")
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
        
        # Choose extraction type
        print(f"\nChoose extraction type:")
        print("1. Last frame")
        print("2. First frame")
        print("3. Frame at specific time")
        print("4. Multiple frames")
        
        extraction_type = input("Enter type (1-4): ").strip()
        
        # Choose image format
        print(f"\nChoose image format:")
        print("1. JPG (smaller file)")
        print("2. PNG (lossless)")
        print("3. BMP (uncompressed)")
        
        format_choice = input("Enter format (1-3): ").strip()
        format_map = {'1': 'jpg', '2': 'png', '3': 'bmp'}
        image_format = format_map.get(format_choice, 'jpg')
        
        output_name = input("Enter output filename (or press Enter for auto): ").strip()
        
        success = False
        
        if extraction_type == "1":
            # Last frame
            if not output_name:
                name, _ = os.path.splitext(selected_video)
                output_name = f"{name}_last_frame.{image_format}"
            
            print(f"\n📸 Extracting last frame...")
            success = extract_last_frame(selected_video, output_name, image_format)
            
        elif extraction_type == "2":
            # First frame
            if not output_name:
                name, _ = os.path.splitext(selected_video)
                output_name = f"{name}_first_frame.{image_format}"
            
            print(f"\n📸 Extracting first frame...")
            success = extract_first_frame(selected_video, output_name, image_format)
            
        elif extraction_type == "3":
            # Frame at specific time
            time_seconds = float(input("Enter time in seconds: "))
            
            if not output_name:
                name, _ = os.path.splitext(selected_video)
                output_name = f"{name}_frame_at_{time_seconds}s.{image_format}"
            
            print(f"\n📸 Extracting frame at {time_seconds}s...")
            success = extract_frame_at_time(selected_video, time_seconds, output_name, image_format)
            
        elif extraction_type == "4":
            # Multiple frames
            num_frames = int(input("Enter number of frames to extract: "))
            output_dir = input("Enter output directory (or press Enter for 'extracted_frames'): ").strip()
            if not output_dir:
                output_dir = "extracted_frames"
            
            print(f"\n📸 Extracting {num_frames} frames...")
            extracted_files = extract_multiple_frames(selected_video, num_frames, output_dir, image_format)
            success = len(extracted_files) > 0
            
            if success:
                print(f"✅ Extracted {len(extracted_files)} frames to {output_dir}")
        
        else:
            print("❌ Invalid extraction type")
            return False
        
        if success:
            print(f"✅ Interactive extraction completed!")
            return True
        else:
            print("❌ Interactive extraction failed")
            return False
            
    except (ValueError, KeyboardInterrupt):
        print("\n❌ Invalid input or cancelled by user")
        return False

def comparison_demo():
    """
    Create a comparison of first vs last frame
    """
    print("🔍 First vs Last Frame Comparison")
    print("=" * 40)
    
    # Find available videos
    available_videos = []
    for file in os.listdir('.'):
        if file.lower().endswith(('.mp4', '.avi', '.mov', '.mkv')):
            available_videos.append(file)
    
    if not available_videos:
        print("❌ No video files found")
        return False
    
    test_video = available_videos[0]
    print(f"📹 Comparing first vs last frame of: {test_video}")
    
    # Extract first frame
    first_result = extract_first_frame(test_video, "comparison_first_frame.jpg", "jpg")
    
    # Extract last frame
    last_result = extract_last_frame(test_video, "comparison_last_frame.jpg", "jpg")
    
    if first_result and last_result:
        first_size = os.path.getsize("comparison_first_frame.jpg") / 1024
        last_size = os.path.getsize("comparison_last_frame.jpg") / 1024
        
        print(f"\n📊 Comparison Results:")
        print(f"🖼️  First frame: comparison_first_frame.jpg ({first_size:.1f} KB)")
        print(f"🖼️  Last frame: comparison_last_frame.jpg ({last_size:.1f} KB)")
        print(f"✅ Comparison completed!")
        return True
    else:
        print("❌ Comparison failed")
        return False

if __name__ == "__main__":
    print("📸 Frame Extraction Examples & Demos")
    print("Choose an option:")
    print("1. Run all examples")
    print("2. Quick demo")
    print("3. Interactive extractor")
    print("4. First vs Last comparison")
    print("5. Exit")
    
    try:
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            example_frame_extraction()
        elif choice == "2":
            quick_frame_demo()
        elif choice == "3":
            interactive_frame_extraction()
        elif choice == "4":
            comparison_demo()
        elif choice == "5":
            print("👋 Goodbye!")
        else:
            print("🔄 Invalid choice, running quick demo by default...")
            quick_frame_demo()
            
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Running quick demo as fallback...")
        quick_frame_demo()