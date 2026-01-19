"""
SnapGrab Configuration and Utilities
"""

from pathlib import Path
from typing import Dict, List
import json


class SnapGrabSettings:
    """Settings management for SnapGrab"""

    CONFIG_DIR = Path.home() / ".snapgrab"
    CONFIG_FILE = CONFIG_DIR / "config.json"

    DEFAULT_SETTINGS = {
        "output_dir": str(Path.home() / "Downloads" / "SnapGrab"),
        "default_quality": "best",
        "default_format": "mp4",
        "keep_temp": False,
        "auto_subtitles": False,
        "max_concurrent": 1,
    }

    @classmethod
    def load(cls) -> Dict:
        """Load settings from config file"""
        if cls.CONFIG_FILE.exists():
            try:
                with open(cls.CONFIG_FILE, "r") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return cls.DEFAULT_SETTINGS.copy()
        return cls.DEFAULT_SETTINGS.copy()

    @classmethod
    def save(cls, settings: Dict) -> None:
        """Save settings to config file"""
        cls.CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(cls.CONFIG_FILE, "w") as f:
            json.dump(settings, f, indent=2)


class URLValidator:
    """Validate and parse URLs"""

    FACEBOOK_PATTERNS = [
        r"facebook\.com/watch",
        r"facebook\.com/reel",
        r"facebook\.com/video\.php",
        r"fb\.watch",
        r"m\.facebook\.com",
    ]

    @staticmethod
    def is_facebook_url(url: str) -> bool:
        """Check if URL is a Facebook URL"""
        import re

        return any(re.search(pattern, url) for pattern in URLValidator.FACEBOOK_PATTERNS)

    @staticmethod
    def extract_video_id(url: str) -> str:
        """Extract video ID from Facebook URL"""
        import re

        patterns = [
            r"v=(\d+)",
            r"reel/(\d+)",
            r"video\.php\?v=(\d+)",
        ]

        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)

        return ""


# Common filename templates for different content types
FILENAME_TEMPLATES = {
    "default": "%(title)s.%(ext)s",
    "with_uploader": "%(uploader)s - %(title)s.%(ext)s",
    "with_date": "%(upload_date)s - %(title)s.%(ext)s",
    "full": "[%(uploader)s] %(title)s (%(upload_date)s).%(ext)s",
}
