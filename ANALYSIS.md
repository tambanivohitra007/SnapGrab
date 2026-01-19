# VidBee Analysis & SnapGrab Implementation

## VidBee Project Analysis

### What is VidBee?

VidBee is a modern, open-source desktop video downloader built with:
- **Frontend**: React + TypeScript + Vite
- **Desktop**: Electron
- **Backend Engine**: yt-dlp
- **Video Processing**: FFmpeg
- **UI Framework**: Tailwind CSS + shadcn/ui

### Key VidBee Features

#### 1. **Global Video Download Support**
- Supports 1000+ websites (YouTube, TikTok, Instagram, Twitter, Facebook, etc.)
- Powered by yt-dlp - a robust YouTube downloader fork
- Extensible architecture for new sites

#### 2. **Quality User Interface**
- Modern, intuitive React-based interface
- Real-time progress tracking
- One-click pause/resume/retry
- Queue management system
- Beautiful visualization

#### 3. **Advanced Features**
- **RSS Auto-Download**: Subscribe to feeds, auto-download new videos
- **Format Selection**: Choose video quality, codec, resolution, FPS
- **Audio Extraction**: Extract audio in various formats
- **Subtitle Support**: Download video subtitles
- **Cookie Support**: For restricted content with authentication
- **Batch Processing**: Playlist and channel downloads

#### 4. **Architecture Highlights**

**yt-dlp Integration:**
- JSON metadata extraction: `yt-dlp -j URL`
- Format listing and analysis
- Smart format selection based on user preferences
- Arguments builder for complex download scenarios

**FFmpeg Integration:**
- Video/audio stream muxing
- Format conversion
- Post-processing

**Download Engine (src/main/lib/download-engine.ts):**
- Queue management
- Concurrent download handling
- Progress tracking
- Error recovery
- Download history persistence

**Format Selection (download-engine/format-utils.ts):**
```typescript
// Example: Select best video+audio combination
format: "bestvideo+bestaudio"
// Or with quality limits
format: "bestvideo[height<=720]+bestaudio"
```

**Settings Management:**
- Persistent user preferences
- Quality defaults
- Download location
- Format preferences
- Cookie storage

### VidBee's Download Flow

```
1. User Input (URL)
   ↓
2. URL Validation (domain check, format validation)
   ↓
3. Metadata Extraction (yt-dlp -j)
   ├─ Title, Duration, Uploader
   ├─ Available Formats
   └─ Thumbnail
   ↓
4. Format Selection (UI allows user choice)
   ├─ Quality preference
   ├─ Video codec selection
   ├─ Audio codec selection
   └─ Container format (.mp4, .mkv, etc.)
   ↓
5. Arguments Building
   ├─ Build yt-dlp command
   ├─ Add FFmpeg parameters
   └─ Set output template
   ↓
6. Download Execution
   ├─ Queue management
   ├─ Progress tracking
   ├─ Error handling
   └─ Stream muxing
   ↓
7. Post-Processing
   ├─ File verification
   ├─ Metadata tagging
   └─ History recording
```

### VidBee Technical Stack

**Frontend (Renderer Process):**
```typescript
// React components for video selection
- DownloadDialog: Main UI
- SingleVideoDownload: Format selection
- PlaylistDownload: Batch downloads
- DownloadQueue: Progress tracking
```

**Backend (Main Process):**
```typescript
// Download engine
- DownloadEngine: Core logic
- YtDlpManager: yt-dlp wrapper
- FFmpegManager: FFmpeg integration
- DownloadQueue: Job management
```

**IPC Communication:**
```typescript
// Electron IPC for renderer↔main process
- getVideoInfo(): Fetch metadata
- startDownload(): Begin download
- cancelDownload(): Stop download
- updateDownloadInfo(): Progress updates
```

---

## SnapGrab Implementation Strategy

### Why CLI Instead of Desktop App?

**Advantages of SnapGrab (CLI-based):**
1. ✅ **Lightweight**: No Electron, no React bundle
2. ✅ **Portable**: Single Python script, cross-platform
3. ✅ **Simple**: Easy to understand and modify
4. ✅ **Scriptable**: Can be automated, integrated with other tools
5. ✅ **Fast**: No UI overhead
6. ✅ **Accessible**: Works in remote/headless environments

**Trade-offs:**
- No GUI (but still very user-friendly)
- No drag-and-drop (but clear CLI interface)
- Single-threaded by default (but batch script available)

### SnapGrab Architecture

```
snapgrab.py (Main CLI)
├─ Command-line interface (Click)
├─ FacebookDownloader class
│  ├─ get_video_info() - Metadata extraction
│  ├─ display_video_info() - Formatted output
│  └─ download() - Download orchestration
└─ Rich output formatting

snapgrab_utils.py (Utilities)
├─ URLValidator - URL parsing/validation
├─ SnapGrabSettings - Config management
└─ Filename templates

Backend Integration
├─ yt-dlp subprocess
└─ FFmpeg (optional)
```

### VidBee Concepts Adapted for SnapGrab

#### 1. **Video Info Extraction**
```python
# VidBee: yt-dlp -j
# SnapGrab: Same approach
subprocess.run(["yt-dlp", "-j", "--no-warnings", url])
```

#### 2. **Quality Selection**
```python
# VidBee quality map (typescript)
bestvideo[height<=720]+bestaudio

# SnapGrab quality map (python)
QUALITY_MAP = {
    "best": "bestvideo+bestaudio",
    "good": "bestvideo[height<=720]+bestaudio",
    "normal": "bestvideo[height<=480]+bestaudio",
    "low": "bestvideo[height<=360]+bestaudio"
}
```

#### 3. **Arguments Building**
```python
# Both build yt-dlp command with similar logic
# VidBee: buildDownloadArgs() in TypeScript
# SnapGrab: Build args list in download() method

args = ["yt-dlp"]
args.extend(["-f", format_selector])
args.extend(["-o", output_path])
args.append(url)
```

#### 4. **Format Validation**
```python
# VidBee filters formats by type (video/audio/all)
# SnapGrab does same with simpler approach

video_formats = [f for f in formats if f.get("vcodec")]
audio_formats = [f for f in formats if f.get("acodec")]
```

#### 5. **Cookie Support**
```python
# VidBee: Stores cookies, passes to yt-dlp
# SnapGrab: Similar, via --cookies argument

args.extend(["--cookies", cookie_file])
```

#### 6. **Progress Tracking**
```python
# VidBee: Real-time progress in Electron
# SnapGrab: Terminal progress bar with Rich

# Parse "[download] 45.0% ..." from stderr
```

---

## Facebook-Specific Considerations

### Facebook URL Patterns Supported
```
facebook.com/watch/?v=VIDEO_ID
facebook.com/reel/VIDEO_ID
facebook.com/video.php?v=VIDEO_ID
fb.watch/SHORT_URL
m.facebook.com/...
```

### Facebook-Specific Challenges

1. **Authentication**
   - Some videos require login
   - Solution: Use cookies file

2. **Rate Limiting**
   - Facebook limits request frequency
   - Solution: Add delays, use batch mode carefully

3. **Content Formats**
   - Videos may be HLS (m3u8) streams
   - Audio quality varies
   - Solution: yt-dlp handles this

4. **Geographic Restrictions**
   - Some content region-locked
   - Solution: Use cookies from correct region

### SnapGrab Facebook Features

```python
# Validate Facebook URL
URLValidator.is_facebook_url(url)

# Detect video type (watch/reel)
URLValidator.extract_video_id(url)

# Handle authentication
--cookies facebook_cookies.txt
```

---

## Feature Parity Comparison

| Feature | VidBee | SnapGrab | Notes |
|---------|--------|----------|-------|
| Video Download | ✅ | ✅ | Core feature |
| Quality Selection | ✅ | ✅ | Simplified to 4 levels |
| Audio Extraction | ✅ | ✅ | --audio-only flag |
| Format Selection | ✅ | ✅ | Codec selection in VidBee only |
| Cookies Support | ✅ | ✅ | For restricted content |
| Batch Download | ✅ | ✅ | Via examples.py |
| Progress Tracking | ✅ | ✅ | Terminal vs GUI |
| Queue Management | ✅ | ✅ | Single vs multiple |
| Settings Storage | ✅ | ✅ | JSON config file |
| Error Handling | ✅ | ✅ | Both robust |
| Subtitles | ✅ | ❌ | Future enhancement |
| RSS Auto-Download | ✅ | ❌ | Future enhancement |
| Scheduling | ❌ | ❌ | Not implemented |
| Browser Extension | ✅ | ❌ | Outside scope |

---

## Implementation Notes

### Core Components Based on VidBee

1. **Download Engine**
   - Concept: VidBee's DownloadEngine class
   - Implementation: FacebookDownloader class in Python
   - Key methods: getVideoInfo(), download()

2. **Format Selection**
   - Concept: VidBee's format filtering logic
   - Implementation: Quality map and yt-dlp format strings
   - Validation: Check available formats

3. **Configuration Management**
   - Concept: VidBee's SettingsManager
   - Implementation: SnapGrabSettings class
   - Storage: ~/.snapgrab/config.json

4. **Progress Tracking**
   - Concept: VidBee's real-time progress UI
   - Implementation: Rich terminal progress bars
   - Source: Parse yt-dlp stderr output

5. **Error Handling**
   - Concept: VidBee's error recovery
   - Implementation: Try-catch blocks, user guidance
   - Feedback: Clear error messages

### Simplifications Made

1. **No GUI** → CLI is faster to develop and more portable
2. **No Electron** → Pure Python, smaller footprint
3. **Single Quality Levels** → 4 presets instead of granular selection
4. **No Codec Selection** → Auto-select best compatible codec
5. **No Playlist UI** → Batch file instead of visual interface

### Extensions Possible

With SnapGrab's modular design, you can easily add:

```python
# Add GUI wrapper (PyQt/Tkinter)
class SnapGrabGUI(FacebookDownloader):
    pass

# Add server mode
class SnapGrabServer:
    @app.post("/download")
    def download_api(url: str):
        pass

# Add daemon mode
class SnapGrabDaemon:
    def watch_folder():
        pass
```

---

## Lessons from VidBee

### What VidBee Does Right

1. **Modular Design**
   - Separate components for each concern
   - Easy to test and extend

2. **Robust Error Handling**
   - Clear error messages
   - Helpful suggestions for recovery

3. **Responsive UX**
   - Real-time progress
   - Immediate feedback

4. **Extensible Architecture**
   - Format selector is pluggable
   - Settings are centralized
   - IPC allows modularity

### What SnapGrab Improves

1. **Simplicity**
   - Smaller learning curve
   - Easier to deploy
   - Pure Python (no Node.js)

2. **Automation**
   - Scriptable batch processing
   - Can be integrated into workflows
   - Easier to schedule

3. **Portability**
   - Single Python script
   - Works on Windows/Mac/Linux
   - No OS-specific UI framework

---

## Testing Strategy

### Unit Tests (test_snapgrab.py)
```python
# URL validation
TestURLValidator:
  - test_facebook_watch_url()
  - test_facebook_reel_url()
  - test_invalid_url()
  - test_extract_video_id()

# Settings
TestSnapGrabSettings:
  - test_load_config()
  - test_save_config()

# Filename templates
TestFilenameTemplates:
  - test_all_templates_exist()
```

### Integration Tests (future)
```python
# Real downloads (with mock)
test_download_video()
test_download_audio()
test_download_with_cookies()
test_batch_download()
```

### Manual Testing
```bash
# Download a public video
python snapgrab.py "https://www.facebook.com/watch/?v=VIDEO_ID"

# Test quality levels
python snapgrab.py URL -q best
python snapgrab.py URL -q low

# Test audio
python snapgrab.py URL --audio-only --format mp3
```

---

## Future Development

### Short Term (v1.1)
- [ ] Batch download with progress tracking
- [ ] Subtitle extraction
- [ ] Download history/favorites
- [ ] Config file editor utility

### Medium Term (v1.5)
- [ ] Web UI (Flask + React)
- [ ] API server mode
- [ ] Scheduled downloads
- [ ] Smart retry logic

### Long Term (v2.0)
- [ ] Desktop app (PyQt/Electron)
- [ ] Browser extension
- [ ] Cloud storage integration
- [ ] Video processing pipeline

---

## References

- **VidBee Repository**: https://github.com/nexmoe/VidBee
- **yt-dlp Documentation**: https://github.com/yt-dlp/yt-dlp
- **FFmpeg**: https://ffmpeg.org/
- **Click CLI Framework**: https://click.palletsprojects.com/
- **Rich Terminal Formatting**: https://rich.readthedocs.io/

---

**Document Version**: 1.0
**Date**: January 2025
**Author**: SnapGrab Team
**License**: MIT
