# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a simple Python utility for downloading YouTube playlists. The project consists of a single script `download_playlist.py` that uses yt-dlp to download videos, descriptions, and transcripts from YouTube playlists into organized directory structures.

## Dependencies and Environment

- Python 3.11+ (virtual environment configured in `.venv/`)
- Primary dependency: `yt-dlp` (YouTube downloader library)
- The project uses a virtual environment managed by uv

## Common Commands

### Setup
```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies (yt-dlp needs to be installed)
pip install yt-dlp
```

### Running the Script
```bash
# Basic usage
python download_playlist.py PLAYLIST_URL

# With custom output directory
python download_playlist.py PLAYLIST_URL -o /path/to/output

# Get help
python download_playlist.py --help
```

## Code Architecture

The script is straightforward:
- `main()`: CLI argument parsing and YoutubeDL configuration
- `_sanitize()`: Filename sanitization utility
- YoutubeDL configuration includes video/audio quality settings, metadata extraction, and subtitle downloading

Output structure: `<base>/<playlist_title>/<index> - <video_title>/<video_title>.<ext>`

The script downloads:
- Video files (best quality, merged to MP4)
- JSON metadata files
- Description files
- VTT subtitle files (English variants + auto-generated fallback)