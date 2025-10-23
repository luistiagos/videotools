"""
Unit tests for the video reverser application
Run with: python -m pytest test_video_reverser.py -v
"""

import unittest
import os
import tempfile
import cv2
import numpy as np
from unittest.mock import patch, MagicMock
import sys
import shutil

# Add the parent directory to the path to import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from reverse_video import reverse_video, batch_reverse_videos

class TestVideoReverser(unittest.TestCase):
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.test_dir = tempfile.mkdtemp()
        self.sample_video_path = os.path.join(self.test_dir, "test_video.mp4")
        self.output_video_path = os.path.join(self.test_dir, "output_video.mp4")
        
        # Create a simple test video
        self.create_test_video(self.sample_video_path)
    
    def tearDown(self):
        """Clean up after each test method."""
        # Remove the temporary directory and all its contents
        shutil.rmtree(self.test_dir, ignore_errors=True)
    
    def create_test_video(self, path, duration_frames=30, fps=10.0):
        """Create a simple test video with colored frames."""
        width, height = 320, 240
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(path, fourcc, fps, (width, height))
        
        if not out.isOpened():
            raise RuntimeError(f"Could not create test video: {path}")
        
        # Create frames with different colors
        colors = [
            (255, 0, 0),    # Red
            (0, 255, 0),    # Green
            (0, 0, 255),    # Blue
            (255, 255, 0),  # Yellow
            (255, 0, 255),  # Magenta
        ]
        
        for i in range(duration_frames):
            # Create a frame with a specific color
            color = colors[i % len(colors)]
            frame = np.full((height, width, 3), color, dtype=np.uint8)
            
            # Add frame number as text
            cv2.putText(frame, f"Frame {i+1}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
            
            out.write(frame)
        
        out.release()
    
    def test_reverse_video_basic(self):
        """Test basic video reversal functionality."""
        success = reverse_video(self.sample_video_path, self.output_video_path)
        
        self.assertTrue(success, "Video reversal should succeed")
        self.assertTrue(os.path.exists(self.output_video_path), "Output video should exist")
        
        # Verify the output video is valid
        cap = cv2.VideoCapture(self.output_video_path)
        self.assertTrue(cap.isOpened(), "Output video should be readable")
        
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.assertGreater(frame_count, 0, "Output video should have frames")
        
        cap.release()
    
    def test_reverse_video_nonexistent_file(self):
        """Test handling of non-existent input files."""
        nonexistent_path = os.path.join(self.test_dir, "nonexistent.mp4")
        success = reverse_video(nonexistent_path, self.output_video_path)
        
        self.assertFalse(success, "Should fail for non-existent input file")
        self.assertFalse(os.path.exists(self.output_video_path), "Output should not be created")
    
    def test_reverse_video_auto_output_name(self):
        """Test automatic output filename generation."""
        success = reverse_video(self.sample_video_path)
        
        self.assertTrue(success, "Video reversal should succeed")
        
        # Check if the auto-generated output file exists
        expected_output = self.sample_video_path.replace('.mp4', '_reversed.mp4')
        self.assertTrue(os.path.exists(expected_output), "Auto-generated output should exist")
        
        # Clean up
        if os.path.exists(expected_output):
            os.remove(expected_output)
    
    def test_reverse_video_custom_fps(self):
        """Test video reversal with custom FPS."""
        custom_fps = 15.0
        success = reverse_video(self.sample_video_path, self.output_video_path, fps=custom_fps)
        
        self.assertTrue(success, "Video reversal with custom FPS should succeed")
        
        # Verify the FPS is set correctly
        cap = cv2.VideoCapture(self.output_video_path)
        actual_fps = cap.get(cv2.CAP_PROP_FPS)
        cap.release()
        
        self.assertAlmostEqual(actual_fps, custom_fps, places=1, 
                              msg="Output FPS should match requested FPS")
    
    def test_batch_reverse_videos(self):
        """Test batch processing of multiple videos."""
        # Create multiple test videos
        video_files = []
        for i in range(3):
            video_path = os.path.join(self.test_dir, f"test_video_{i}.mp4")
            self.create_test_video(video_path, duration_frames=10)
            video_files.append(video_path)
        
        # Create output directory
        output_dir = os.path.join(self.test_dir, "reversed_videos")
        
        # Process batch
        successful_files = batch_reverse_videos(self.test_dir, output_dir)
        
        self.assertEqual(len(successful_files), 3, "Should process all 3 videos")
        self.assertTrue(os.path.exists(output_dir), "Output directory should be created")
        
        # Check that output files exist
        for i in range(3):
            expected_output = os.path.join(output_dir, f"test_video_{i}_reversed.mp4")
            self.assertTrue(os.path.exists(expected_output), 
                          f"Output file {expected_output} should exist")
    
    def test_batch_reverse_videos_empty_directory(self):
        """Test batch processing with empty directory."""
        empty_dir = os.path.join(self.test_dir, "empty")
        os.makedirs(empty_dir)
        
        successful_files = batch_reverse_videos(empty_dir)
        
        self.assertEqual(len(successful_files), 0, "Should return empty list for empty directory")
    
    def test_batch_reverse_videos_nonexistent_directory(self):
        """Test batch processing with non-existent directory."""
        nonexistent_dir = os.path.join(self.test_dir, "nonexistent")
        
        successful_files = batch_reverse_videos(nonexistent_dir)
        
        self.assertEqual(len(successful_files), 0, "Should return empty list for non-existent directory")
    
    @patch('builtins.input', return_value='n')
    def test_large_video_warning(self, mock_input):
        """Test memory warning for large videos."""
        # Create a mock video capture that reports very large dimensions
        with patch('cv2.VideoCapture') as mock_cap:
            mock_instance = MagicMock()
            mock_cap.return_value = mock_instance
            
            # Mock video properties for a very large video
            mock_instance.isOpened.return_value = True
            mock_instance.get.side_effect = lambda prop: {
                cv2.CAP_PROP_FRAME_COUNT: 1000,
                cv2.CAP_PROP_FPS: 30.0,
                cv2.CAP_PROP_FRAME_WIDTH: 3840,  # 4K width
                cv2.CAP_PROP_FRAME_HEIGHT: 2160,  # 4K height
            }.get(prop, 0)
            
            success = reverse_video(self.sample_video_path, self.output_video_path)
            
            # Should fail because user chose 'n' when warned about memory usage
            self.assertFalse(success, "Should fail when user cancels due to memory warning")
            mock_input.assert_called_once()
    
    def test_video_properties_preserved(self):
        """Test that video properties are preserved during reversal."""
        # Get original video properties
        original_cap = cv2.VideoCapture(self.sample_video_path)
        original_width = int(original_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        original_height = int(original_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        original_fps = original_cap.get(cv2.CAP_PROP_FPS)
        original_frame_count = int(original_cap.get(cv2.CAP_PROP_FRAME_COUNT))
        original_cap.release()
        
        # Reverse the video
        success = reverse_video(self.sample_video_path, self.output_video_path)
        self.assertTrue(success, "Video reversal should succeed")
        
        # Check reversed video properties
        reversed_cap = cv2.VideoCapture(self.output_video_path)
        reversed_width = int(reversed_cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        reversed_height = int(reversed_cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        reversed_fps = reversed_cap.get(cv2.CAP_PROP_FPS)
        reversed_frame_count = int(reversed_cap.get(cv2.CAP_PROP_FRAME_COUNT))
        reversed_cap.release()
        
        # Verify properties are preserved
        self.assertEqual(original_width, reversed_width, "Width should be preserved")
        self.assertEqual(original_height, reversed_height, "Height should be preserved")
        self.assertAlmostEqual(original_fps, reversed_fps, places=1, msg="FPS should be preserved")
        self.assertEqual(original_frame_count, reversed_frame_count, "Frame count should be preserved")

class TestVideoReverserIntegration(unittest.TestCase):
    """Integration tests for the video reverser."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.test_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up after tests."""
        shutil.rmtree(self.test_dir, ignore_errors=True)
    
    def test_end_to_end_workflow(self):
        """Test complete workflow from input to output."""
        # Create test video
        input_video = os.path.join(self.test_dir, "input.mp4")
        output_video = os.path.join(self.test_dir, "output.mp4")
        
        # Create a simple test video
        width, height, fps = 160, 120, 5.0
        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(input_video, fourcc, fps, (width, height))
        
        # Create 10 frames with different colors
        for i in range(10):
            color = (i * 25, (i * 50) % 255, (i * 75) % 255)
            frame = np.full((height, width, 3), color, dtype=np.uint8)
            out.write(frame)
        
        out.release()
        
        # Reverse the video
        success = reverse_video(input_video, output_video)
        
        # Verify success
        self.assertTrue(success)
        self.assertTrue(os.path.exists(output_video))
        
        # Verify output video is readable and has correct properties
        cap = cv2.VideoCapture(output_video)
        self.assertTrue(cap.isOpened())
        
        output_frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        output_fps = cap.get(cv2.CAP_PROP_FPS)
        output_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        output_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        
        cap.release()
        
        # Verify properties
        self.assertEqual(output_frame_count, 10)
        self.assertAlmostEqual(output_fps, fps, places=1)
        self.assertEqual(output_width, width)
        self.assertEqual(output_height, height)

if __name__ == '__main__':
    # Run the tests
    unittest.main(verbosity=2)