# SnapGrab - FAQ

## General Questions

### What is SnapGrab?
SnapGrab is a simple command-line tool to download videos and reels from Facebook. It's inspired by VidBee and powered by yt-dlp.

### Is it free?
Yes! SnapGrab is open-source and completely free to use.

### Is it legal?
SnapGrab itself is a tool. How you use it depends on your local laws and Facebook's Terms of Service. Always respect copyright and only download content you have rights to.

---

## Installation & Setup

### How do I install SnapGrab?
```bash
git clone https://github.com/yourusername/SnapGrab.git
cd SnapGrab
pip install -r requirements.txt
```

### What's required?
- Python 3.8 or newer
- yt-dlp (installed via pip)
- FFmpeg (optional, for some features)

### How do I install FFmpeg?
**Windows (with chocolatey):**
```bash
choco install ffmpeg
```

**macOS (with homebrew):**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

### I get "yt-dlp not found" error
Install it with:
```bash
pip install -U yt-dlp
```

---

## Usage Questions

### How do I download a Facebook video?
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID"
```

### What quality options are available?
- `best`: Highest available quality (default)
- `good`: Up to 720p
- `normal`: Up to 480p
- `low`: Up to 360p

Example:
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" -q good
```

### How do I download audio only?
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID" --audio-only --format mp3
```

### Where are downloaded videos saved?
By default: `~/Downloads/SnapGrab/`

Change it with:
```bash
python snapgrab.py URL -o "~/Videos/Facebook"
```

### Can I use a custom filename?
Yes! Use the `-f` option with yt-dlp format variables:

```bash
python snapgrab.py URL -f "%(uploader)s - %(title)s.%(ext)s"
```

**Common variables:**
- `%(title)s` - Video title
- `%(uploader)s` - Channel/uploader name
- `%(upload_date)s` - Upload date (YYYYMMDD)
- `%(duration)s` - Duration in seconds
- `%(ext)s` - File extension

---

## Troubleshooting

### "Video not found" error
1. Check the URL is correct
2. Verify the video is public
3. Try opening the URL in your browser first
4. Update yt-dlp: `pip install -U yt-dlp`

### Download fails or hangs
1. Check your internet connection
2. Try a simpler quality level: `-q low`
3. Try without audio: `--video-only`
4. Check if Facebook has rate-limited your IP (wait a few hours)

### Video is private/requires login
Use cookies to log in:

1. Export cookies from your browser using an extension
2. Save to a file (Netscape format)
3. Use it:
```bash
python snapgrab.py URL --cookies cookies.txt
```

**Browser Extensions for Exporting Cookies:**
- Get cookies.txt (Chrome/Firefox/Safari)
- Export Cookies (Chrome)
- Cookie Quick Manager (Firefox)

### FFmpeg errors
Install FFmpeg or use `--video-only`:
```bash
python snapgrab.py URL --video-only
```

### Performance is slow
1. Reduce quality: `-q low`
2. Close other applications
3. Check your internet speed
4. Try from a different network

### Downloads keep getting interrupted
1. Reduce quality: `-q normal`
2. Try smaller videos first
3. Check your internet stability
4. Disable VPN if using one

---

## Advanced Usage

### Batch download multiple videos
Create `urls.txt`:
```
https://www.facebook.com/watch/?v=ID1
https://www.facebook.com/watch/?v=ID2
https://www.facebook.com/watch/?v=ID3
```

Then run:
```bash
python examples.py urls.txt ~/Downloads best
```

### Download playlist
```bash
python snapgrab.py "https://www.facebook.com/playlist/URL" -f "%(playlist_index)s - %(title)s.%(ext)s"
```

### Get video info without downloading
```bash
yt-dlp -j "https://www.facebook.com/watch/?v=VIDEO_ID" | python -m json.tool
```

---

## Common Issues

### "This video is not available"
The video may have been deleted, made private, or geo-restricted. There's nothing you can do.

### "Click-through agreement" error
Some content requires accepting terms. Try:
1. Open the URL in your browser
2. Accept any terms
3. Export cookies
4. Use with `--cookies`

### "Too many requests" error
Facebook is rate-limiting you. Wait a few hours before retrying.

### Video quality is poor
- Try updating yt-dlp: `pip install -U yt-dlp`
- Check available formats with: `yt-dlp -F URL`
- Manually select format: `yt-dlp -f 22 URL`

---

## Getting Help

- Check the README.md
- Review existing issues on GitHub
- Create a new issue with:
  - Full error message
  - Command you ran
  - Your OS and Python version
  - Output of `yt-dlp --version`

---

## Contributing

Found a bug? Have a feature request? Check CONTRIBUTING.md for guidelines!
