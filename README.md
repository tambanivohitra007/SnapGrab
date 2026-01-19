# SnapGrab - Facebook Video & Reel Downloader

A simple, fast, and reliable command-line tool to download videos and reels from Facebook. Built with Python and powered by `yt-dlp`.

## Features

- ✨ **Easy to Use**: Simple one-command download
- 🎬 **Video Support**: Downloads FB videos, reels, and lives
- ⚡ **Fast**: Efficient parallel processing
- 🎨 **Quality Options**: Choose video resolution and format
- 📁 **Custom Output**: Specify where to save files
- 🔐 **Cookies Support**: Download restricted content with proper authentication
- 📊 **Progress Tracking**: Real-time download progress

## Requirements

- Python 3.8+
- `yt-dlp` (installed automatically)
- FFmpeg (optional, for video conversion)

## Installation

1. Clone or download this repository
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Quick Start

### Download a Facebook Video

```bash
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID"
```

### Download with Custom Options

```bash
# Save to specific folder
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" -o "~/Downloads/Facebook"

# Download audio only
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" --audio-only

# Download highest quality
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" -q best

# Use cookies for restricted content
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" --cookies "cookies.txt"
```

## Usage

```bash
python snapgrab.py [OPTIONS] URL

Options:
  -o, --output PATH        Output directory (default: Downloads/SnapGrab)
  -q, --quality QUALITY    Video quality: best, good, normal, low (default: best)
  --audio-only             Download audio only
  --video-only             Download video only
  --format FORMAT          Output format: mp4, mkv, webm (default: mp4)
  --cookies FILE           Path to cookies file for authentication
  -f, --filename TEMPLATE  Custom filename template
  --keep-temp              Keep temporary files
  -h, --help              Show help message
  --version               Show version
```

## Examples

### Download a Reel
```bash
python snapgrab.py "https://www.facebook.com/reel/VIDEO_ID"
```

### Download Multiple Videos
```bash
# Save URLs in a file (one per line)
cat > urls.txt << EOF
https://www.facebook.com/watch/?v=ID1
https://www.facebook.com/watch/?v=ID2
EOF

python snapgrab.py --batch urls.txt
```

### Download with Custom Filename
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" \
  -f "%(uploader)s - %(title)s.%(ext)s"
```

## Architecture

SnapGrab is inspired by [VidBee](https://github.com/nexmoe/VidBee) and uses:

- **yt-dlp**: Powerful backend for video extraction and metadata
- **Python**: Cross-platform compatibility
- **Click**: Clean CLI interface
- **Rich**: Beautiful terminal output

## How It Works

1. **URL Validation**: Validates Facebook URL format
2. **Metadata Extraction**: Uses `yt-dlp` to fetch video information
3. **Quality Selection**: Analyzes available formats and selects requested quality
4. **Download**: Efficiently downloads video and audio streams
5. **Post-processing**: Muxes video/audio if needed using FFmpeg

## Supported URLs

- `https://www.facebook.com/watch/?v=VIDEO_ID`
- `https://www.facebook.com/reel/VIDEO_ID`
- `https://www.facebook.com/video.php?v=VIDEO_ID`
- `https://facebook.com/...` (all variants)

## Troubleshooting

### "Video not found" error
- Check if the URL is correct
- Verify the video is public or use cookies for private videos
- Try the URL in your browser first

### Download fails
- Update yt-dlp: `pip install -U yt-dlp`
- Install FFmpeg for video processing
- Check your internet connection

### Cookies not working
- Export cookies from browser using proper extension
- Ensure cookies file is in Netscape format
- Check cookies haven't expired

## Limitations

- **Facebook Terms**: Always respect Facebook's Terms of Service
- **Copyright**: Only download content you have rights to
- **Rate Limiting**: Facebook may rate-limit requests; add delays between downloads

## License

MIT License - See LICENSE file for details

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Request features
- Submit pull requests

## Support

For issues, questions, or suggestions:
- Create an issue on GitHub
- Check FAQ in documentation
- Review yt-dlp documentation for advanced options

## Inspiration

Built with inspiration from [VidBee](https://github.com/nexmoe/VidBee), a modern desktop video downloader for 1000+ websites.

---

**Note**: Use responsibly and respect copyright laws and platform terms of service.
