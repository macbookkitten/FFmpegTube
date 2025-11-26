import argparse
import sys
from pathlib import Path

try:
    from yt_dlp import YoutubeDL
except ImportError:
    print("This script requires 'yt-dlp'. Install it with:\n")
    print("  pip install yt-dlp\n")
    sys.exit(1)


def download_video(url: str, output_dir: Path) -> None:
    """
    Download a YouTube video at the best available quality,
    with both video and audio merged into a single MP4.
    """
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        # Best video + best audio, prefer MP4/M4A, fall back gracefully
        "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best",
        "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": False,
        # Ensure output is a single MP4 file (uses ffmpeg)
        "merge_output_format": "mp4",
    }

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Download highest quality videos from YouTube using yt-dlp."
    )
    parser.add_argument(
        "url",
        help="YouTube video URL",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="downloads",
        help="Output directory (default: downloads)",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)

    url = args.url.strip()
    if not url:
        print("Error: URL cannot be empty.", file=sys.stderr)
        return 1

    output_dir = Path(args.output).expanduser().resolve()

    try:
        download_video(url, output_dir)
        print(f"\nDownloaded video to: {output_dir}")
        return 0
    except KeyboardInterrupt:
        print("\nDownload cancelled by user.", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"\nError while downloading: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
