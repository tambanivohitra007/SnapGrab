# Quick Start Guide

## 🚀 Get Started in 2 Minutes

### Step 1: Install
```bash
pip install -r requirements.txt
```

### Step 2: Download a Video
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=YOUR_VIDEO_ID"
```

That's it! Your video will be saved to `~/Downloads/SnapGrab/`

---

## Common Tasks

### Download a Reel
```bash
python snapgrab.py "https://www.facebook.com/reel/YOUR_REEL_ID"
```

### Save to Custom Folder
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=ID" -o "~/My Videos"
```

### Download Lower Quality (Faster)
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=ID" -q low
```

### Download Audio Only
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=ID" --audio-only --format mp3
```

### Batch Download
Create a file `videos.txt` with one URL per line:
```
https://www.facebook.com/watch/?v=ID1
https://www.facebook.com/watch/?v=ID2
https://www.facebook.com/watch/?v=ID3
```

Then run:
```bash
python examples.py videos.txt
```

---

## Getting Help

- 📖 Full documentation: See `README.md`
- ❓ FAQ: See `FAQ.md`
- 🐛 Report bugs: Create a GitHub issue
- 💡 Feature requests: Create a GitHub issue

---

## Next Steps

1. Explore different quality options: `best`, `good`, `normal`, `low`
2. Try custom filenames: `-f "%(uploader)s - %(title)s.%(ext)s"`
3. Set up batch downloads for multiple videos
4. Check FAQ for troubleshooting

**Happy downloading! 🎉**
