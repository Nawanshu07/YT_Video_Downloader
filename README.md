YouTube Video Downloader

A simple YouTube downloader built with Python. It can download YouTube videos at a selected quality, or save audio-only MP3 files.

Features:
- Download YouTube videos using a URL.
- Download audio only as an MP3.
- Supports multiple video qualities:
  - 144p
  - 240p
  - 360p
  - 480p
  - 720p
  - 1080p
  - 1440p
  - 2160p (4K)
- Automatically selects the best available quality when best is selected.
- Automatically merges video and audio streams using FFmpeg.
- Prevents playlist downloads by processing only the specified video.
- Automatically creates a downloads folder for downloaded files.
- Supports both interactive input and command-line arguments.
- Automatically detects FFmpeg installed on the system and falls back to imageio-ffmpeg.
- Provides basic error handling for invalid quality selections and download failures.

Usage:

```powershell
python main.py
```

Download the best available video:

```powershell
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" best
```

Download a specific video quality:

```powershell
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" 720p
```

Download audio only:

```powershell
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" audio
```
