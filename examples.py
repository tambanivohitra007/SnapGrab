"""
Advanced examples for SnapGrab
"""

# Example 1: Download a Facebook reel in best quality
# python snapgrab.py "https://www.facebook.com/reel/123456789" -q best

# Example 2: Download audio only (for music videos)
# python snapgrab.py "https://www.facebook.com/watch/?v=123456789" --audio-only --format mp3

# Example 3: Download video to custom location with custom filename
# python snapgrab.py "https://www.facebook.com/watch/?v=123456789" \
#   -o "/path/to/folder" \
#   -f "%(upload_date)s - %(uploader)s - %(title)s.%(ext)s"

# Example 4: Download with cookies for restricted content
# python snapgrab.py "https://www.facebook.com/watch/?v=123456789" \
#   --cookies "facebook_cookies.txt"

# Example 5: Download multiple videos in a batch

import subprocess
import sys
from pathlib import Path


def batch_download(urls_file: str, output_dir: str = None, quality: str = "best"):
    """
    Download multiple Facebook videos from a file

    Args:
        urls_file: Path to file containing URLs (one per line)
        output_dir: Directory to save videos
        quality: Video quality (best, good, normal, low)
    """
    urls_file = Path(urls_file)

    if not urls_file.exists():
        print(f"Error: File not found: {urls_file}")
        return False

    urls = [line.strip() for line in urls_file.read_text().splitlines() if line.strip()]

    if not urls:
        print("Error: No URLs found in file")
        return False

    print(f"Found {len(urls)} URLs to download")

    for idx, url in enumerate(urls, 1):
        print(f"\n[{idx}/{len(urls)}] Downloading: {url}")

        cmd = ["python", "snapgrab.py", url, "-q", quality]

        if output_dir:
            cmd.extend(["-o", output_dir])

        result = subprocess.run(cmd)

        if result.returncode != 0:
            print(f"Warning: Failed to download {url}")

    print("\nBatch download completed!")
    return True


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python examples.py <urls_file> [output_dir] [quality]")
        print("Example: python examples.py urls.txt ~/Downloads best")
        sys.exit(1)

    urls_file = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else None
    quality = sys.argv[3] if len(sys.argv) > 3 else "best"

    batch_download(urls_file, output_dir, quality)
