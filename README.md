YouTube Video Downloader

A simple and efficient YouTube Video Downloader built with Python that allows users to download YouTube videos by providing a video URL and selecting their preferred video quality.

Features->
-Download YouTube videos using a URL.
-Supports multiple video qualities:
     144p
     240p
     360p
     480p
     720p
     1080p
     1440p
     2160p (4K)
     
-Automatically selects the best available quality when best is selected.

-Automatically merges video and audio streams using FFmpeg.

-Prevents playlist downloads by processing only the specified video.

-Automatically creates a downloads folder for downloaded videos.

-Supports both interactive input and command-line arguments.

-Automatically detects FFmpeg installed on the system and falls back to imageio-ffmpeg.

-Provides basic error handling for invalid quality selections and download failures.
