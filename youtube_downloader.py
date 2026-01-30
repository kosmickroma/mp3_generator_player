#!/usr/bin/env python3
"""
YouTube Audio Downloader
Downloads audio from YouTube URLs and creates playlists for easy playback.
"""

import subprocess
from pathlib import Path
import sys


def download_songs(urls, output_dir="my_music"):
    """
    Download audio from YouTube URLs and create a playlist.

    Args:
        urls: List of YouTube URLs
        output_dir: Directory to save downloaded audio files

    Returns:
        List of downloaded file paths
    """
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    print("\n" + "="*60)
    print("🎵 YouTube Audio Downloader")
    print("="*60)

    downloaded = []

    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] {url}")

        output_template = str(output_path / f"%(title)s.%(ext)s")

        cmd = [
            'yt-dlp',
            '-f', 'bestaudio',  # Download best audio format available
            '-o', output_template,
            '--no-playlist',
            '--no-warnings',
            url
        ]

        try:
            print("   Downloading...")
            result = subprocess.run(cmd, capture_output=True, text=True)

            if result.returncode == 0:
                # List files in output dir (newest first)
                files = sorted(
                    output_path.glob("*"),
                    key=lambda x: x.stat().st_mtime,
                    reverse=True
                )
                if files and files[0].suffix != '.m3u':
                    print(f"   ✓ {files[0].name}")
                    downloaded.append(files[0])
            else:
                print(f"   ❌ Failed")
                if "ERROR" in result.stderr:
                    error_msg = result.stderr.split('ERROR:')[1].split('\n')[0]
                    print(f"   {error_msg}")

        except Exception as e:
            print(f"   ❌ Error: {e}")

    if downloaded:
        # Create M3U playlist file
        playlist_file = output_path / "playlist.m3u"
        with open(playlist_file, 'w', encoding='utf-8') as f:
            f.write("#EXTM3U\n")
            for song in downloaded:
                f.write(f"{song.name}\n")

        print("\n" + "="*60)
        print(f"✅ Downloaded {len(downloaded)} audio files!")
        print(f"📁 Location: {output_path.absolute()}/")
        print(f"🎵 Playlist: playlist.m3u")
        print("="*60)
        print(f"\nTo play: vlc {playlist_file}")

        return downloaded
    else:
        print("\n⚠ No files downloaded")
        return []


def main():
    """Interactive mode for downloading YouTube audio."""
    print("YouTube Audio Downloader\n")

    if len(sys.argv) > 1:
        # Command-line mode
        urls = sys.argv[1:]
        folder = "my_music"
    else:
        # Interactive mode
        print("Paste YouTube URL(s) separated by commas:")
        urls_input = input("> ").strip()

        if not urls_input:
            print("\n💡 Usage:")
            print("   Interactive: python3 youtube_downloader.py")
            print("   CLI: python3 youtube_downloader.py URL1 URL2 URL3")
            print("\n   Or import in Python:")
            print("   >>> from youtube_downloader import download_songs")
            print("   >>> download_songs(['url1', 'url2'], 'my_playlist')")
            return

        urls = [u.strip() for u in urls_input.split(',') if u.strip()]
        folder = input("\nSave to folder [my_music]: ").strip() or "my_music"

    files = download_songs(urls, folder)

    if files:
        print(f"\n📋 Downloaded Files:")
        for f in files:
            print(f"   • {f.name}")


if __name__ == "__main__":
    main()
