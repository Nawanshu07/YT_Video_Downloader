from pathlib import Path
from shutil import which
import sys
from typing import Optional
import imageio_ffmpeg
from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


ALLOWED_QUALITIES = {"144", "240", "360", "480", "720", "1080", "1440", "2160"}
AUDIO_MODE_ALIASES = {"audio", "mp3"}
VIDEO_MODE_ALIASES = {"video", "mp4"}


def ask_for_link() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1].strip()

    return input("Paste the YouTube link: ").strip()


def normalize_download_mode(mode: str) -> str:
    mode = mode.strip().lower()
    if not mode or mode in VIDEO_MODE_ALIASES:
        return "video"

    if mode in AUDIO_MODE_ALIASES:
        return "audio"

    raise ValueError("Download type must be video or audio.")


def find_cli_download_mode() -> Optional[str]:
    for option in sys.argv[2:]:
        normalized = option.strip().lower()
        if normalized in AUDIO_MODE_ALIASES | VIDEO_MODE_ALIASES:
            return normalize_download_mode(normalized)

    return None


def ask_for_download_mode() -> str:
    cli_mode = find_cli_download_mode()
    if cli_mode:
        return cli_mode

    if len(sys.argv) > 2:
        return "video"

    mode = input("Download type (video/audio, default video): ")
    return normalize_download_mode(mode)


def find_cli_quality() -> Optional[str]:
    for option in sys.argv[2:]:
        normalized = option.strip().lower()
        if normalized in AUDIO_MODE_ALIASES | VIDEO_MODE_ALIASES:
            continue

        return normalized.removesuffix("p")

    return None


def ask_for_quality() -> str:
    cli_quality = find_cli_quality()
    if cli_quality:
        return cli_quality

    quality = input(
        "Video quality (best/144p/240p/360p/480p/720p/1080p/1440p/2160p, default best): "
    )
    return quality.strip().lower().removesuffix("p") or "best"


def make_video_format(quality: str) -> str:
    if quality == "best":
        return "bestvideo*+bestaudio/best"

    if quality not in ALLOWED_QUALITIES:
        choices = ", ".join(["best", *sorted(ALLOWED_QUALITIES, key=int)])
        raise ValueError(f"That quality is not available. Pick one of: {choices}")

    return f"bestvideo*[height<={quality}]+bestaudio/best[height<={quality}]"


def make_download_settings(download_mode: str, download_folder: Path, quality: str = "best") -> dict:
    base_settings = {
        "ffmpeg_location": find_ffmpeg(),
        "noplaylist": True,
    }

    if download_mode == "audio":
        return {
            **base_settings,
            "format": "bestaudio/best",
            "outtmpl": str(download_folder / "%(title).200s [audio].%(ext)s"),
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        }

    return {
        **base_settings,
        "format": make_video_format(quality),
        "outtmpl": str(download_folder / "%(title).200s [%(height)sp].%(ext)s"),
    }


def find_ffmpeg() -> str:
    if which("ffmpeg"):
        return "ffmpeg"

    return imageio_ffmpeg.get_ffmpeg_exe()


def main() -> int:
    link = ask_for_link()
    if not link:
        print("No link added.")
        return 1

    try:
        download_mode = ask_for_download_mode()
        quality = ask_for_quality() if download_mode == "video" else "best"
    except ValueError as error:
        print(error)
        return 1

    download_folder = Path("downloads")
    download_folder.mkdir(exist_ok=True)

    settings = make_download_settings(download_mode, download_folder, quality)

    try:
        with YoutubeDL(settings) as downloader:
            downloader.download([link])
    except DownloadError as error:
        print(f"Download failed: {error}")
        return 1

    print(f"Done. Saved the {download_mode} here: {download_folder.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
