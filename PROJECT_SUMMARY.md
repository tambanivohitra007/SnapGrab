# SnapGrab - Project Summary

## 📋 Overview

SnapGrab is a simple, lightweight command-line tool to download videos and reels from Facebook. Inspired by the architecture and design principles of [VidBee](https://github.com/nexmoe/VidBee), SnapGrab brings video downloading to the command line with Python.

## 📦 What's Included

### Core Application Files
- **snapgrab.py** - Main application with CLI interface and download engine
- **snapgrab_utils.py** - Utilities for URL validation, settings, and helpers
- **setup.py** - Package setup for pip installation
- **requirements.txt** - Python dependencies

### Documentation
- **README.md** - Full documentation with features and usage
- **QUICK_START.md** - Get started in 2 minutes
- **FAQ.md** - Common questions and troubleshooting
- **CONTRIBUTING.md** - Guidelines for contributors
- **ARCHITECTURE.md** - Technical architecture and design
- **ANALYSIS.md** - VidBee analysis and SnapGrab implementation details

### Development Files
- **test_snapgrab.py** - Unit tests for core functionality
- **examples.py** - Example batch download script
- **.gitignore** - Git ignore rules
- **urls.txt.example** - Example batch download file
- **LICENSE** - MIT License

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Download a video
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID"

# 3. Check your Downloads/SnapGrab folder!
```

## ✨ Key Features

✅ **Easy to Use** - Single command to download
✅ **Quality Selection** - Choose from best, good, normal, or low
✅ **Audio Extraction** - Extract audio as MP3 or other formats
✅ **Custom Output** - Save to any location
✅ **Batch Download** - Download multiple videos from a file
✅ **Cookie Support** - Download restricted content
✅ **Terminal UI** - Beautiful progress bars with Rich
✅ **Cross-Platform** - Works on Windows, Mac, and Linux

## 📊 Architecture Highlights

### Design Philosophy
- **Lightweight**: Single Python script, no heavy frameworks
- **Modular**: Clear separation of concerns
- **Extensible**: Easy to add features
- **Simple**: Minimal dependencies
- **Inspired by VidBee**: Proven download engine architecture

### Core Components
1. **FacebookDownloader** - Main download handler
2. **URLValidator** - URL parsing and validation
3. **SnapGrabSettings** - Configuration management
4. **yt-dlp Integration** - Powerful download backend

## 📚 Documentation Structure

```
📖 README.md
   ├─ Features overview
   ├─ Installation steps
   ├─ Usage examples
   ├─ Advanced options
   ├─ Architecture explanation
   └─ Troubleshooting

⚡ QUICK_START.md
   └─ Get started in 2 minutes

❓ FAQ.md
   ├─ General questions
   ├─ Installation help
   ├─ Usage guide
   ├─ Troubleshooting tips
   └─ Advanced topics

🏗️ ARCHITECTURE.md
   ├─ Component overview
   ├─ Data flow diagrams
   ├─ Configuration system
   ├─ Error handling
   └─ Performance considerations

📋 ANALYSIS.md
   ├─ VidBee analysis
   ├─ Design decisions
   ├─ Feature comparison
   ├─ Implementation notes
   └─ Future roadmap

🤝 CONTRIBUTING.md
   └─ Contribution guidelines

📄 LICENSE
   └─ MIT License
```

## 🎯 Usage Examples

### Basic Download
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=123456789"
```

### Lower Quality (Faster)
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=123456789" -q low
```

### Audio Only
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=123456789" \
  --audio-only --format mp3
```

### Custom Location
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=123456789" \
  -o "~/My Videos"
```

### Batch Download
```bash
python examples.py urls.txt
```

## 🔧 Technical Stack

- **Language**: Python 3.8+
- **CLI Framework**: Click
- **UI Framework**: Rich (terminal formatting)
- **Download Engine**: yt-dlp
- **Video Processing**: FFmpeg (optional)
- **Testing**: Pytest
- **Package Management**: pip

## 📖 How It Works

```
1. URL Input
   ↓
2. Validation (is it Facebook?)
   ↓
3. Fetch Metadata (video title, duration, formats)
   ↓
4. Show Video Info to User
   ↓
5. Build Download Command
   ↓
6. Execute Download with Progress Tracking
   ↓
7. Mux Video/Audio if Needed
   ↓
8. Saved to Output Directory
```

## 🌟 Why SnapGrab?

| Aspect | SnapGrab | Desktop App |
|--------|----------|-------------|
| Size | ~20KB | ~200MB |
| Setup Time | 1 minute | 5 minutes |
| Learning Curve | Low | Medium |
| Automation | Easy | Hard |
| Scriptable | Yes | No |
| Remote/SSH | Works | Doesn't work |
| Dependencies | Python + libs | Electron + Node |

## 📋 Feature Checklist

- [x] Download Facebook videos
- [x] Download Facebook reels
- [x] Quality selection (4 levels)
- [x] Audio extraction
- [x] Custom output directory
- [x] Custom filenames
- [x] Cookie support for restricted content
- [x] Batch downloads via examples.py
- [x] Progress tracking
- [x] Error handling and recovery
- [x] Configuration management
- [x] Cross-platform support
- [ ] GUI mode (future)
- [ ] Scheduled downloads (future)
- [ ] Subtitle extraction (future)
- [ ] RSS auto-download (future)

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=snapgrab

# Run specific test
pytest test_snapgrab.py::TestURLValidator::test_facebook_watch_url
```

## 🔍 Quality Assurance

- Unit tests for URL validation
- Settings management tests
- Filename template tests
- Integration test examples
- Error handling validation

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation
```bash
# Clone repository
git clone <repository-url>
cd SnapGrab

# Install dependencies
pip install -r requirements.txt

# Verify installation
python snapgrab.py --version
```

### First Download
```bash
python snapgrab.py "https://www.facebook.com/watch/?v=YOUR_VIDEO_ID"
```

## 📁 Project Structure

```
SnapGrab/
├── snapgrab.py              # Main application
├── snapgrab_utils.py        # Utilities and helpers
├── setup.py                 # Package setup
├── requirements.txt         # Dependencies
├── test_snapgrab.py         # Tests
├── examples.py              # Batch download example
├── README.md                # Full documentation
├── QUICK_START.md           # Quick start guide
├── FAQ.md                   # Frequently asked questions
├── ARCHITECTURE.md          # Technical architecture
├── ANALYSIS.md              # VidBee analysis
├── CONTRIBUTING.md          # Contributing guidelines
├── LICENSE                  # MIT License
├── .gitignore               # Git ignore rules
└── urls.txt.example         # Example URLs file
```

## 🤝 Contributing

We welcome contributions! Check [CONTRIBUTING.md](CONTRIBUTING.md) for:
- Development setup
- Code standards
- Testing requirements
- PR guidelines

## 📄 License

MIT License - Free to use, modify, and distribute

## 🙏 Credits

- **Inspiration**: [VidBee](https://github.com/nexmoe/VidBee) - A modern desktop video downloader
- **Backend**: [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Powerful video downloader
- **UI Framework**: [Rich](https://rich.readthedocs.io/) - Beautiful terminal formatting
- **CLI Framework**: [Click](https://click.palletsprojects.com/) - CLI creation kit

## 💬 Support

- 📖 Read [README.md](README.md) for full documentation
- ❓ Check [FAQ.md](FAQ.md) for common issues
- 🐛 Report bugs via GitHub issues
- 💡 Suggest features via GitHub discussions

## 🎯 Next Steps

1. **Try It**: Download your first video
2. **Explore**: Try different quality levels
3. **Automate**: Use batch downloads
4. **Customize**: Create custom filenames
5. **Contribute**: Help improve SnapGrab

---

**Version**: 1.0.0
**Release Date**: January 2025
**License**: MIT
**Status**: Beta (Fully functional)

Happy downloading! 🎉
