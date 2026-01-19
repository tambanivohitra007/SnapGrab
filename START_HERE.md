# 🎯 START HERE - SnapGrab Quick Navigation

Welcome to **SnapGrab**! A simple Python CLI tool to download Facebook videos and reels.

## ⚡ 30-Second Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download a video
python snapgrab.py "https://www.facebook.com/watch/?v=YOUR_VIDEO_ID"

# 3. Done! Video saved to ~/Downloads/SnapGrab/
```

## 📚 Documentation Roadmap

### 🟢 Start Here (Choose Your Path)

**I'm a User:**
→ Read [QUICK_START.md](QUICK_START.md) (5 min)

**I'm a Developer:**
→ Read [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) (10 min)

**I'm Researching:**
→ Read [ANALYSIS.md](ANALYSIS.md) (20 min)

**I'm Contributing:**
→ Read [CONTRIBUTING.md](CONTRIBUTING.md) (5 min)

### 🔵 Full Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| [QUICK_START.md](QUICK_START.md) | Get started fast | 5 min |
| [README.md](README.md) | Full documentation | 15 min |
| [FAQ.md](FAQ.md) | Q&A & troubleshooting | 10 min |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Technical design | 20 min |
| [ANALYSIS.md](ANALYSIS.md) | VidBee analysis | 20 min |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Project overview | 10 min |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute | 5 min |
| [INDEX.md](INDEX.md) | Navigation guide | 5 min |

## 📦 What's Included

```
Core Application
├── snapgrab.py          Main application (450+ lines)
├── snapgrab_utils.py    Utilities (100+ lines)
└── setup.py             Package setup

Documentation
├── README.md            Complete guide
├── QUICK_START.md       Get started quickly
├── FAQ.md               Q&A
├── ARCHITECTURE.md      Technical details
├── ANALYSIS.md          VidBee analysis
├── CONTRIBUTING.md      Contribution guide
├── PROJECT_SUMMARY.md   Project overview
└── INDEX.md             Navigation

Testing & Examples
├── test_snapgrab.py     Unit tests
├── examples.py          Batch download example
└── urls.txt.example     Sample URLs

Configuration
├── requirements.txt     Dependencies
├── setup.py             Package config
├── .gitignore          Git rules
└── LICENSE             MIT License
```

## ✨ Key Features

✅ Download Facebook videos, reels, and more  
✅ Choose quality: best, good, normal, low  
✅ Extract audio (MP3, M4A, etc.)  
✅ Custom output locations  
✅ Batch download multiple videos  
✅ Cookie support for restricted content  
✅ Cross-platform (Windows, Mac, Linux)  
✅ Clear error messages  
✅ Real-time progress tracking  

## 🚀 Common Commands

```bash
# Basic download
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID"

# Lower quality (faster)
python snapgrab.py URL -q low

# Audio only
python snapgrab.py URL --audio-only --format mp3

# Custom location
python snapgrab.py URL -o "~/My Videos"

# Batch download (see examples.py)
python examples.py urls.txt
```

## ❓ Need Help?

| Question | Answer |
|----------|--------|
| How do I install? | See [QUICK_START.md](QUICK_START.md) |
| It's not working | Check [FAQ.md](FAQ.md) |
| How does it work? | See [ARCHITECTURE.md](ARCHITECTURE.md) |
| Can I modify it? | Yes! Check [CONTRIBUTING.md](CONTRIBUTING.md) |
| All options? | See [README.md](README.md) |

## 📋 Project Stats

- **17 Files** total
- **750 Lines** of code
- **2,860 Lines** of documentation
- **MIT License** (free to use & modify)
- **Python 3.8+** required

## 🎯 Next Steps

1. ✅ Run: `pip install -r requirements.txt`
2. ✅ Try: `python snapgrab.py --version`
3. ✅ Download your first video
4. ✅ Bookmark [FAQ.md](FAQ.md)
5. ✅ Explore advanced options in [README.md](README.md)

## 📞 Find Everything

**Full Navigation Guide:** See [INDEX.md](INDEX.md)

**Quick Links:**
- Getting started: [QUICK_START.md](QUICK_START.md)
- Problems: [FAQ.md](FAQ.md)
- How it works: [ARCHITECTURE.md](ARCHITECTURE.md)
- Want to code: [CONTRIBUTING.md](CONTRIBUTING.md)
- All features: [README.md](README.md)

---

**Version**: 1.0.0 | **License**: MIT | **Status**: ✅ Ready to Use

**Let's download some videos!** 🎬
