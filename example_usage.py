"""
Example usage of the reverse_video function
This file demonstrates various ways to use the video reversal script
"""

from reverse_video import reverse_video, batch_reverse_videos
import os

def example_single_video():
    """
    Example 1: Reverse a single video file
    """
    print("=" * 60)
    print("Example 1: Single Video Reversal")
    print("=" * 60)
    
    # Replace with your actual video file path
    input_video = "sample_video.mp4"
    
    if os.path.exists(input_video):
        print(f"🎬 Reversing video: {input_video}")
        success = reverse_video(input_video)
        if success:
            print("✅ Video reversed successfully!")
        else:
            print("❌ Failed to reverse video")
    else:
        print(f"⚠️  Sample video '{input_video}' not found.")
        print("Please place a video file named 'sample_video.mp4' in this directory or update the path.")

def example_custom_output():
    """
    Example 2: Reverse video with custom output filename and FPS
    """
    print("\n" + "=" * 60)
    print("Example 2: Custom Output and FPS")
    print("=" * 60)
    
    input_video = "sample_video.mp4"
    output_video = "my_awesome_reversed_video.mp4"
    custom_fps = 30.0
    
    if os.path.exists(input_video):
        print(f"🎬 Reversing video with custom settings:")
        print(f"   Input: {input_video}")
        print(f"   Output: {output_video}")
        print(f"   FPS: {custom_fps}")
        
        success = reverse_video(input_video, output_video, custom_fps)
        if success:
            print("✅ Video reversed with custom settings!")
        else:
            print("❌ Failed to reverse video")
    else:
        print(f"⚠️  Sample video '{input_video}' not found.")

def example_batch_processing():
    """
    Example 3: Batch process multiple videos
    """
    print("\n" + "=" * 60)
    print("Example 3: Batch Processing")
    print("=" * 60)
    
    # Create a sample directory structure
    input_dir = "sample_videos"
    output_dir = "reversed_videos"
    
    # Check if sample directory exists
    if os.path.exists(input_dir):
        print(f"🎬 Processing all videos in: {input_dir}")
        print(f"📁 Output directory: {output_dir}")
        
        successful_files = batch_reverse_videos(input_dir, output_dir)
        
        if successful_files:
            print(f"✅ Successfully processed {len(successful_files)} videos!")
            for file in successful_files:
                print(f"   ✓ {os.path.basename(file)}")
        else:
            print("❌ No videos were processed successfully")
    else:
        print(f"⚠️  Sample directory '{input_dir}' not found.")
        print("Create a directory called 'sample_videos' and add some video files to test batch processing.")

def create_sample_structure():
    """
    Create sample directory structure for testing
    """
    print("\n" + "=" * 60)
    print("Creating Sample Directory Structure")
    print("=" * 60)
    
    # Create directories
    directories = ["sample_videos", "reversed_videos", "test_videos"]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")
    
    # Create a sample README in each directory
    sample_readme_content = """# Sample Videos Directory

Place your video files here for testing the video reversal script.

Supported formats:
- MP4
- AVI
- MOV
- MKV
- WMV
- FLV
- WEBM

Example files to test:
- short_clip.mp4
- dancing_video.avi
- nature_scene.mov
"""
    
    with open("sample_videos/README.md", "w", encoding="utf-8") as f:
        f.write(sample_readme_content)
    
    print("📝 Created sample README files")
    print("\n✅ Sample directory structure created!")
    print("\n📋 Next steps:")
    print("   1. Add video files to the 'sample_videos' directory")
    print("   2. Run the examples to test video reversal")

def interactive_demo():
    """
    Interactive demonstration of the video reversal features
    """
    print("\n" + "=" * 60)
    print("🎬 Interactive Video Reversal Demo")
    print("=" * 60)
    
    while True:
        print("\nChoose an option:")
        print("1. Reverse a single video")
        print("2. Batch reverse videos in a directory")
        print("3. Create sample directory structure")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            video_path = input("Enter the path to your video file: ").strip()
            if os.path.exists(video_path):
                output_path = input("Enter output path (or press Enter for auto): ").strip()
                if not output_path:
                    output_path = None
                
                fps_input = input("Enter FPS (or press Enter for original): ").strip()
                fps = float(fps_input) if fps_input else None
                
                print(f"\n🎬 Processing video: {video_path}")
                success = reverse_video(video_path, output_path, fps)
                
                if success:
                    print("✅ Video processed successfully!")
                else:
                    print("❌ Failed to process video")
            else:
                print(f"❌ Video file not found: {video_path}")
        
        elif choice == "2":
            directory = input("Enter directory path containing videos: ").strip()
            output_dir = input("Enter output directory (or press Enter for same directory): ").strip()
            if not output_dir:
                output_dir = None
            
            if os.path.exists(directory):
                print(f"\n🎬 Processing videos in: {directory}")
                successful_files = batch_reverse_videos(directory, output_dir)
                print(f"✅ Processed {len(successful_files)} videos successfully!")
            else:
                print(f"❌ Directory not found: {directory}")
        
        elif choice == "3":
            create_sample_structure()
        
        elif choice == "4":
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-4.")

def main():
    """
    Main function to run all examples
    """
    print("🎬 Video Reversal Examples")
    print("=" * 60)
    
    # Run examples
    example_single_video()
    example_custom_output()
    example_batch_processing()
    create_sample_structure()
    
    # Ask if user wants interactive demo
    print("\n" + "=" * 60)
    response = input("Would you like to run the interactive demo? (y/n): ").strip().lower()
    if response == 'y':
        interactive_demo()
    else:
        print("👋 Examples completed! Check the created files and directories.")

if __name__ == "__main__":
    main()