"""
Example usage of the combine_videos function
Demonstrates various ways to combine multiple videos
"""

from combine_videos import combine_videos
import os

def example_combine_usage():
    """
    Examples of how to use the combine_videos function
    """
    
    print("🎬 Video Combiner Examples")
    print("=" * 50)
    
    # Example 1: Basic combination of 2 videos
    video_list_1 = ["rvideo.mp4", "rvideo_reversed.mp4"]
    
    print("\n1️⃣ Example 1: Basic combination of 2 videos")
    print(f"Videos to combine: {video_list_1}")
    
    # Check if files exist
    existing_videos = [v for v in video_list_1 if os.path.exists(v)]
    
    if len(existing_videos) >= 2:
        print("✅ Videos found, combining...")
        result = combine_videos(existing_videos, "example1_basic_combined.mp4")
        if result:
            print("✅ Example 1 completed successfully!")
    else:
        print("⚠️ Not enough videos found for this example")
        print(f"Available videos: {existing_videos}")
    
    print("\n" + "="*50)
    
    # Example 2: Combination with custom settings
    video_list_2 = ["rvideo.mp4", "rvideo_reversed.mp4"]
    
    print("\n2️⃣ Example 2: Combination with custom settings")
    print(f"Videos to combine: {video_list_2}")
    print("Settings: 30 FPS, 720x720 resolution, padding method")
    
    existing_videos_2 = [v for v in video_list_2 if os.path.exists(v)]
    if len(existing_videos_2) >= 2:
        print("✅ Videos found, combining with custom settings...")
        result = combine_videos(
            existing_videos_2, 
            "example2_custom_settings.mp4", 
            target_fps=30.0, 
            target_resolution=(720, 720),
            resize_method='pad'
        )
        if result:
            print("✅ Example 2 completed successfully!")
    else:
        print("⚠️ Not enough videos found for this example")
    
    print("\n" + "="*50)
    
    # Example 3: Multiple videos combination
    print("\n3️⃣ Example 3: Multiple videos combination")
    
    # Find all available video files
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    print(f"📁 Found {len(available_videos)} video files:")
    for video in available_videos:
        print(f"   - {video}")
    
    if len(available_videos) >= 3:
        # Use first 3 videos for demo
        multi_videos = available_videos[:3]
        print(f"\n🎬 Combining first 3 videos: {multi_videos}")
        
        result = combine_videos(multi_videos, "example3_multiple_videos.mp4")
        if result:
            print("✅ Example 3 completed successfully!")
    else:
        print("⚠️ Need at least 3 video files for this example")
        if len(available_videos) >= 2:
            print("🔄 Using available videos for a smaller demo...")
            result = combine_videos(available_videos[:2], "example3_available_videos.mp4")
            if result:
                print("✅ Modified Example 3 completed!")
    
    print("\n" + "="*50)
    
    # Example 4: Different resize methods comparison
    print("\n4️⃣ Example 4: Testing different resize methods")
    
    test_videos = ["rvideo.mp4", "rvideo_reversed.mp4"]
    existing_test_videos = [v for v in test_videos if os.path.exists(v)]
    
    if len(existing_test_videos) >= 2:
        methods = ['stretch', 'pad', 'crop']
        
        for method in methods:
            output_name = f"example4_method_{method}.mp4"
            print(f"🔄 Creating video with '{method}' method: {output_name}")
            
            result = combine_videos(
                existing_test_videos,
                output_name,
                target_resolution=(640, 480),  # Different aspect ratio to test resize
                resize_method=method
            )
            
            if result:
                print(f"   ✅ {method} method completed!")
            else:
                print(f"   ❌ {method} method failed!")
    else:
        print("⚠️ Not enough videos found for resize method comparison")
    
    print("\n" + "="*50)
    
    # Example 5: Create a story sequence
    print("\n5️⃣ Example 5: Create a story sequence")
    
    story_videos = available_videos[:4] if len(available_videos) >= 4 else available_videos
    
    if len(story_videos) >= 2:
        print(f"🎬 Creating story sequence with {len(story_videos)} videos:")
        for i, video in enumerate(story_videos, 1):
            print(f"   Chapter {i}: {video}")
        
        result = combine_videos(
            story_videos,
            "example5_story_sequence.mp4",
            target_fps=24.0  # Cinematic frame rate
        )
        
        if result:
            print("✅ Story sequence created successfully!")
    else:
        print("⚠️ Need at least 2 videos for story sequence")
    
    print("\n🎉 All examples completed!")
    print("\n📁 Check your directory for the following output files:")
    
    output_files = [
        "example1_basic_combined.mp4",
        "example2_custom_settings.mp4", 
        "example3_multiple_videos.mp4",
        "example3_available_videos.mp4",
        "example4_method_stretch.mp4",
        "example4_method_pad.mp4",
        "example4_method_crop.mp4",
        "example5_story_sequence.mp4"
    ]
    
    for file in output_files:
        if os.path.exists(file):
            size = os.path.getsize(file) / (1024 * 1024)  # MB
            print(f"   ✅ {file} ({size:.1f} MB)")

def quick_combine_demo():
    """
    Quick demo function for immediate testing
    """
    print("🚀 Quick Combine Demo")
    print("=" * 30)
    
    # Use existing videos in the directory
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    print(f"📁 Found {len(available_videos)} video files:")
    for i, video in enumerate(available_videos, 1):
        size = os.path.getsize(video) / (1024 * 1024)  # MB
        print(f"   {i}. {video} ({size:.1f} MB)")
    
    if len(available_videos) >= 2:
        # Take first 2 videos for quick demo
        demo_videos = available_videos[:2]
        print(f"\n🎬 Combining first 2 videos: {demo_videos}")
        
        result = combine_videos(demo_videos, "quick_demo_combined.mp4")
        
        if result:
            print("✅ Quick demo completed! Check 'quick_demo_combined.mp4'")
            output_size = os.path.getsize("quick_demo_combined.mp4") / (1024 * 1024)
            print(f"📊 Output size: {output_size:.1f} MB")
            return True
        else:
            print("❌ Quick demo failed!")
            return False
    else:
        print("⚠️ Need at least 2 video files for demo")
        if len(available_videos) == 1:
            print("💡 Tip: Add more video files to the directory or use the reverse feature to create a second video")
        return False

def interactive_combine():
    """
    Interactive function to let user choose videos to combine
    """
    print("🎮 Interactive Video Combiner")
    print("=" * 35)
    
    # List available videos
    available_videos = []
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv']
    
    for file in os.listdir('.'):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            available_videos.append(file)
    
    if len(available_videos) < 2:
        print("❌ Need at least 2 video files for combining")
        return False
    
    print(f"📁 Available videos ({len(available_videos)} files):")
    for i, video in enumerate(available_videos, 1):
        size = os.path.getsize(video) / (1024 * 1024)  # MB
        print(f"   {i}. {video} ({size:.1f} MB)")
    
    print("\n🎯 Enter the numbers of videos you want to combine (e.g., 1,2,3):")
    try:
        choices = input("Your choice: ").strip()
        indices = [int(x.strip()) - 1 for x in choices.split(',')]
        
        selected_videos = []
        for idx in indices:
            if 0 <= idx < len(available_videos):
                selected_videos.append(available_videos[idx])
            else:
                print(f"⚠️ Invalid choice: {idx + 1}")
        
        if len(selected_videos) < 2:
            print("❌ Need at least 2 videos selected")
            return False
        
        print(f"\n✅ Selected videos: {selected_videos}")
        
        # Get output filename
        output_name = input("Enter output filename (or press Enter for 'interactive_combined.mp4'): ").strip()
        if not output_name:
            output_name = "interactive_combined.mp4"
        
        if not output_name.endswith('.mp4'):
            output_name += '.mp4'
        
        print(f"\n🎬 Combining {len(selected_videos)} videos into '{output_name}'...")
        
        result = combine_videos(selected_videos, output_name)
        
        if result:
            print(f"✅ Interactive combination completed! Check '{output_name}'")
            return True
        else:
            print("❌ Interactive combination failed!")
            return False
            
    except (ValueError, KeyboardInterrupt):
        print("\n❌ Invalid input or cancelled by user")
        return False

if __name__ == "__main__":
    print("🎬 Video Combiner Examples & Demos")
    print("Choose an option:")
    print("1. Run all examples")
    print("2. Quick demo with available videos")
    print("3. Interactive video combiner")
    print("4. Exit")
    
    try:
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            example_combine_usage()
        elif choice == "2":
            quick_combine_demo()
        elif choice == "3":
            interactive_combine()
        elif choice == "4":
            print("👋 Goodbye!")
        else:
            print("🔄 Invalid choice, running all examples by default...")
            example_combine_usage()
            
    except KeyboardInterrupt:
        print("\n\n👋 Cancelled by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ An error occurred: {e}")
        print("Running quick demo as fallback...")
        quick_combine_demo()