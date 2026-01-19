"""
Tests for SnapGrab
"""

import unittest
from pathlib import Path
import tempfile
from unittest.mock import patch, MagicMock

from snapgrab_utils import URLValidator, SnapGrabSettings, FILENAME_TEMPLATES


class TestURLValidator(unittest.TestCase):
    """Test URL validation"""

    def test_facebook_watch_url(self):
        """Test Facebook watch URL validation"""
        url = "https://www.facebook.com/watch/?v=12345"
        self.assertTrue(URLValidator.is_facebook_url(url))

    def test_facebook_reel_url(self):
        """Test Facebook reel URL validation"""
        url = "https://www.facebook.com/reel/12345"
        self.assertTrue(URLValidator.is_facebook_url(url))

    def test_facebook_video_php_url(self):
        """Test Facebook video.php URL validation"""
        url = "https://www.facebook.com/video.php?v=12345"
        self.assertTrue(URLValidator.is_facebook_url(url))

    def test_fb_watch_url(self):
        """Test fb.watch short URL validation"""
        url = "https://fb.watch/abc123/"
        self.assertTrue(URLValidator.is_facebook_url(url))

    def test_invalid_url(self):
        """Test invalid URL validation"""
        url = "https://youtube.com/watch?v=12345"
        self.assertFalse(URLValidator.is_facebook_url(url))

    def test_extract_video_id_from_watch(self):
        """Test extracting video ID from watch URL"""
        url = "https://www.facebook.com/watch/?v=123456789"
        vid = URLValidator.extract_video_id(url)
        self.assertEqual(vid, "123456789")

    def test_extract_video_id_from_reel(self):
        """Test extracting video ID from reel URL"""
        url = "https://www.facebook.com/reel/987654321"
        vid = URLValidator.extract_video_id(url)
        self.assertEqual(vid, "987654321")


class TestFilenameTemplates(unittest.TestCase):
    """Test filename templates"""

    def test_default_template_exists(self):
        """Test default template exists"""
        self.assertIn("default", FILENAME_TEMPLATES)

    def test_all_templates_are_strings(self):
        """Test all templates are strings"""
        for name, template in FILENAME_TEMPLATES.items():
            self.assertIsInstance(template, str)


class TestSnapGrabSettings(unittest.TestCase):
    """Test settings management"""

    @patch.object(SnapGrabSettings, "CONFIG_DIR")
    def test_default_settings(self, mock_config_dir):
        """Test default settings"""
        mock_config_dir.return_value = Path(tempfile.gettempdir())
        settings = SnapGrabSettings.load()
        self.assertIn("output_dir", settings)
        self.assertIn("default_quality", settings)


if __name__ == "__main__":
    unittest.main()
