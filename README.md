# ytpldl

Download YouTube playlists with videos, descriptions, and transcripts.

## Quick Start

```bash
# Setup
uv venv
source .venv/bin/activate
uv pip install yt-dlp

# Download playlist
python download_playlist.py "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID"

# Custom output directory
python download_playlist.py "https://www.youtube.com/playlist?list=YOUR_PLAYLIST_ID" -o ~/Downloads/my_playlist
```

## What it downloads

- Videos (best quality, MP4)
- Metadata (JSON)
- Descriptions (text)
- Transcripts (VTT subtitles)

## Output structure

```
output_dir/
└── Playlist Name/
    ├── 1 - Video Title/
    │   ├── Video Title.mp4
    │   ├── Video Title.info.json
    │   ├── Video Title.description
    │   └── Video Title.en.vtt
    └── 2 - Next Video/
        └── ...
```