#!/usr/bin/env python
"""
Setup script for SnapGrab
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="snapgrab",
    version="1.0.0",
    description="A simple CLI tool to download videos and reels from Facebook",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="SnapGrab Contributors",
    author_email="dev@snapgrab.io",
    url="https://github.com/yourusername/SnapGrab",
    license="MIT",
    py_modules=["snapgrab", "snapgrab_utils"],
    install_requires=[
        "yt-dlp>=2024.1.1",
        "click>=8.1.7",
        "rich>=13.7.0",
        "requests>=2.31.0",
    ],
    entry_points={
        "console_scripts": [
            "snapgrab=snapgrab:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Internet",
        "Topic :: Multimedia :: Video",
    ],
    python_requires=">=3.8",
    keywords="facebook video downloader reel cli yt-dlp",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/SnapGrab/issues",
        "Source": "https://github.com/yourusername/SnapGrab",
        "Documentation": "https://github.com/yourusername/SnapGrab#readme",
    },
)
