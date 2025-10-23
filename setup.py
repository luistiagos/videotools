"""
Video Reverser Setup Script
This script helps install the video reverser package and its dependencies.
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements from requirements.txt
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="video-reverser",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="A Python tool to reverse video files using OpenCV",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/video-reverser",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Multimedia :: Video",
        "Topic :: Multimedia :: Video :: Conversion",
    ],
    python_requires=">=3.6",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "reverse-video=reverse_video:main",
        ],
    },
    keywords="video, reverse, opencv, multimedia, video-processing",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/video-reverser/issues",
        "Source": "https://github.com/yourusername/video-reverser",
        "Documentation": "https://github.com/yourusername/video-reverser#readme",
    },
)