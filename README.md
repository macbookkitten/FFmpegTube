## FFmpegTube

Simple command‑line tool to download the highest quality video from YouTube using `yt-dlp` and save it as an `.mp4` file.

### Requirements

- Python 3.10+
- `ffmpeg` available on your system `PATH`

### Installation

```bash
pip install -r requirements.txt
```

### Basic usage

Download a single video to the default `downloads` folder in the project directory:

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Advanced usage

Specify a custom output folder:

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" -o "H:/Videos"
```

### Notes

- The `downloads` folder is ignored by Git and is safe to use for temporary files.
- The script tries to get the best combined video + audio stream available.

