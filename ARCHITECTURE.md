# SnapGrab Architecture

## Overview

SnapGrab is a Python-based CLI application inspired by [VidBee](https://github.com/nexmoe/VidBee) for downloading videos and reels from Facebook. It follows a modular, extensible design.

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────┐
│                    SnapGrab CLI                         │
│              (snapgrab.py - Entry Point)                │
└──────────────────┬──────────────────────────────────────┘
                   │
        ┌──────────┼──────────┐
        ▼          ▼          ▼
   ┌────────┐ ┌──────────┐ ┌──────────┐
   │ Config │ │Validators│ │ Download │
   │Manager │ │& Parsers │ │  Engine  │
   └────────┘ └──────────┘ └────┬─────┘
        │          │             │
        │          │    ┌────────┼─────────┐
        │          │    ▼        ▼         ▼
        │          │  ┌─────────────────────────┐
        │          │  │   yt-dlp (Backend)      │
        │          │  │                         │
        │          │  │ - URL Parsing           │
        │          │  │ - Metadata Extraction   │
        │          │  │ - Format Selection      │
        │          │  │ - Download Management   │
        │          │  └─────────────────────────┘
        │          │              │
        │          │              ▼
        │          │  ┌─────────────────────────┐
        │          │  │   FFmpeg (Optional)     │
        │          │  │   - Video Muxing        │
        │          │  │   - Format Conversion   │
        │          │  └─────────────────────────┘
        ▼          ▼
   ┌──────────────────────────┐
   │  File System Storage     │
   │  (~/Downloads/SnapGrab)  │
   └──────────────────────────┘
```

## Core Components

### 1. **Main CLI (snapgrab.py)**
- Entry point for all operations
- Command-line argument parsing (via Click)
- User interaction and feedback (via Rich)
- Download orchestration

**Key Classes:**
- `FacebookDownloader`: Main download handler
- `SnapGrabConfig`: Configuration and constants

### 2. **Utilities Module (snapgrab_utils.py)**
- URL validation and parsing
- Settings management
- Filename templates
- Helper functions

**Key Classes:**
- `URLValidator`: Parse and validate Facebook URLs
- `SnapGrabSettings`: Configuration persistence
- `FILENAME_TEMPLATES`: Predefined filename formats

### 3. **Backend: yt-dlp**
SnapGrab leverages `yt-dlp` for heavy lifting:
- Video URL parsing
- Metadata extraction (title, uploader, duration, etc.)
- Format/codec listing
- Download execution
- Stream merging

### 4. **Optional: FFmpeg**
Used for:
- Muxing video and audio streams
- Format conversion
- Video processing

## Data Flow

### Download Process Flow

```
1. User Input
   └─> URL + Options

2. Validation
   ├─> URL Format Check
   ├─> Domain Verification
   └─> Credentials (if needed)

3. Metadata Extraction
   ├─> yt-dlp -j (JSON format)
   ├─> Parse Video Info
   ├─> List Available Formats
   └─> Display to User

4. Quality/Format Selection
   ├─> User Choice or Default
   ├─> Format Mapping
   └─> Build yt-dlp Arguments

5. Download
   ├─> Create Output Directory
   ├─> Execute yt-dlp
   ├─> Monitor Progress
   ├─> Handle Interruptions
   └─> FFmpeg Muxing (if needed)

6. Completion
   ├─> Verify File
   ├─> Display Summary
   └─> Store in History
```

## Configuration Management

### Config File Location
- **Path**: `~/.snapgrab/config.json`
- **Auto-created**: On first run

### Default Settings
```json
{
  "output_dir": "~/Downloads/SnapGrab",
  "default_quality": "best",
  "default_format": "mp4",
  "keep_temp": false,
  "auto_subtitles": false,
  "max_concurrent": 1
}
```

## Quality Levels

| Level  | Resolution | Use Case |
|--------|-----------|----------|
| best   | Original  | Maximum quality, larger file |
| good   | ≤720p     | Good balance of quality/size |
| normal | ≤480p     | Faster download |
| low    | ≤360p     | Quick download, mobile |

## URL Support

SnapGrab recognizes these Facebook URL patterns:

- `facebook.com/watch/?v=VIDEO_ID`
- `facebook.com/reel/VIDEO_ID`
- `facebook.com/video.php?v=VIDEO_ID`
- `fb.watch/SHORT_URL`
- `m.facebook.com/...` (mobile)

## Error Handling

### Error Categories

1. **Network Errors**
   - Invalid URL
   - Connection timeout
   - Rate limiting

2. **Content Errors**
   - Video not found
   - Restricted/private
   - Geographic restriction

3. **System Errors**
   - Insufficient disk space
   - Permission denied
   - Missing dependencies

### Recovery Strategy
- Clear error messages
- Suggestions for resolution
- Graceful degradation
- Optional fallback modes

## Extensibility

### Adding New Features

1. **New Quality Level**
   - Edit `QUALITY_MAP` in `snapgrab_utils.py`

2. **New Filename Template**
   - Add to `FILENAME_TEMPLATES` in `snapgrab_utils.py`

3. **New Download Source**
   - yt-dlp supports 1000+ sites
   - Update `FACEBOOK_DOMAINS` to `SUPPORTED_DOMAINS`

4. **New Output Format**
   - Add format to CLI options
   - Validate with FFmpeg

## Testing

### Test Coverage
- URL validation tests
- Settings management tests
- Template tests
- Integration tests (mocked yt-dlp)

### Running Tests
```bash
pytest
pytest --cov=snapgrab
```

## Performance Considerations

### Optimization Points
1. **Parallel Downloads**: Batch mode can use job queue
2. **Caching**: Metadata caching to avoid re-fetching
3. **Bandwidth**: Quality selection affects speed
4. **Storage**: Temp files cleanup

### Recommended Limits
- Single file: ≤2 GB
- Batch downloads: 1 concurrent (respect rate limits)
- Metadata cache: 1 hour TTL

## Security

### Safety Features
1. **URL Validation**: Only Facebook URLs allowed
2. **Path Sanitization**: Prevents directory traversal
3. **Filename Sanitization**: Removes special characters
4. **Cookie Handling**: Secure storage recommendations

### Best Practices
- Verify content rights before downloading
- Use dedicated cookie file (don't commit)
- Keep dependencies updated
- Review yt-dlp security advisories

## Future Enhancements

### Planned Features
- [ ] GUI mode (PyQt/Tkinter)
- [ ] Scheduled downloads
- [ ] Playlist support
- [ ] Subtitle extraction
- [ ] Post-processing filters
- [ ] Download history
- [ ] Resume partial downloads
- [ ] Concurrent downloads

### Possible Integrations
- Desktop notifications
- Cloud storage upload
- Metadata tagging
- Video conversion presets

## Comparison with VidBee

| Feature | SnapGrab | VidBee |
|---------|----------|--------|
| Platform | CLI | Desktop App |
| Language | Python | TypeScript |
| UI | Terminal | GUI |
| Performance | Fast | Very Fast |
| Learning Curve | Low | Low |
| Customization | High | Medium |
| Dependencies | Minimal | More |

## Dependencies

### Direct Dependencies
```
yt-dlp       - Video download engine
click         - CLI framework
rich          - Terminal formatting
requests      - HTTP utilities
```

### Optional Dependencies
```
ffmpeg        - Video processing (system-level)
pytest        - Testing framework
```

### System Requirements
- Python 3.8+
- 200MB disk space (base)
- 500MB per typical video
- Internet connection

## Troubleshooting Flow

```
User reports issue
    │
    ├─> Check yt-dlp version
    ├─> Verify URL format
    ├─> Test with sample video
    ├─> Check dependencies
    ├─> Review error logs
    └─> Compare with VidBee behavior
```

---

**Last Updated**: January 2025
**Version**: 1.0.0
**License**: MIT
