from pathlib import Path
from shutil import which
import sys
import imageio_ffmpeg
from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError


ALLOWED_QUALITIES = {"144", "240", "360", "480", "720", "1080", "1440", "2160"}


def ask_for_link() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1].strip()

    return input("Paste the YouTube link: ").strip()


def ask_for_quality() -> str:
    if len(sys.argv) > 2:
        return sys.argv[2].strip().lower().removesuffix("p")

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
        quality = ask_for_quality()
        video_format = make_video_format(quality)
    except ValueError as error:
        print(error)
        return 1

    download_folder = Path("downloads")
    download_folder.mkdir(exist_ok=True)

    settings = {
        "ffmpeg_location": find_ffmpeg(),
        "format": video_format,
        "noplaylist": True,
        "outtmpl": str(download_folder / "%(title).200s [%(height)sp].%(ext)s"),
    }

    try:
        with YoutubeDL(settings) as downloader:
            downloader.download([link])
    except DownloadError as error:
        print(f"Download failed: {error}")
        return 1

    print(f"Done. Saved the video here: {download_folder.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
