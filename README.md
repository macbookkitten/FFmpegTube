## YouTube Downloader CLI

Simple command-line tool to download the highest quality video from YouTube using `yt-dlp`.

### Setup

1. **Create / activate a virtual environment** (optional but recommended).
2. **Install dependencies**:

```bash
pip install -r requirements.txt
```

### Usage

Basic usage (downloads to a `downloads` folder in the project directory):

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

Specify a custom output folder:

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" -o "H:/Videos"
```

The script will:

- Download the **best available video + audio**.
- Save as an `.mp4` file named after the video title.


