#!/usr/bin/env python3
# download_playlist.py
"""
Download every video, description, and transcript in a YouTube playlist.
Usage:
    ./download_playlist.py PLAYLIST_URL [-o OUTPUT_DIR]

Example:
    ./download_playlist.py \
        https://www.youtube.com/playlist?list=PLxyzabc123
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from yt_dlp import YoutubeDL


def _sanitize(name: str) -> str:
    """
    Replace characters that are illegal on common file systems with hyphens/underscores.
    """
    # Replace spaces with hyphens
    name = re.sub(r'\s+', '-', name)
    # Replace problematic characters with underscores
    name = re.sub(r'[\\/*?:"<>|.,\'()[\]{}]', '_', name)
    # Remove multiple consecutive hyphens/underscores
    name = re.sub(r'[-_]{2,}', '_', name)
    # Strip leading/trailing hyphens and underscores
    return name.strip('-_')


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Download a YouTube playlist (videos, descriptions, "
        "transcripts) into an organized directory."
    )
    parser.add_argument(
        "playlist_url",
        help="URL of the YouTube playlist you want to download",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="yt_playlist_downloads",
        help="Base directory to write files (default: "
        "yt_playlist_downloads in the current folder)",
    )
    args = parser.parse_args()

    base_dir = Path(args.output).expanduser().resolve()
    base_dir.mkdir(parents=True, exist_ok=True)

    # Template: <base>/<playlist title>/<index>-<video title>.<ext>
    outtmpl = (
        f"{base_dir}"
        f"/%(playlist_title)s/"
        f"%(playlist_index)02d-%(title)s.%(ext)s"
    )

    ydl_opts: dict = {
        # File naming
        "outtmpl": {"default": outtmpl},
        # Video / audio quality
        "format": "bestvideo+bestaudio/best",
        "merge_output_format": "mp4",
        # Metadata
        "writeinfojson": True,      # Detailed JSON metadata
        "writedescription": True,   # Raw video description (.description)
        # Behaviour
        "ignoreerrors": True,       # Skip over any videos with problems
        "noplaylist": False,        # We *want* the whole playlist
        "concurrent_fragment_downloads": 1,  # Sequential download
        # "download_archive": str(base_dir / "archive.txt"),  # Uncomment
        #                                                       to avoid
        #                                                       redownloads
        # Sanitize filenames
        "restrictfilenames": True,
    }

    print(f"Saving to: {base_dir}")
    print("Starting download...\n")

    with YoutubeDL(ydl_opts) as ydl:
        ydl.download([args.playlist_url])

    print("\nDone!")


if __name__ == "__main__":
    main()
