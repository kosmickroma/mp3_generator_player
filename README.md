# YouTube Audio Downloader

A lightweight Python tool for downloading audio from YouTube videos and generating playlists for offline playback.

## Features

- Download audio from YouTube URLs in best available quality
- Automatically create M3U playlist files
- Support for batch downloads
- Simple CLI and interactive modes
- No audio conversion required (downloads native format)

## Prerequisites

- Python 3.6+
- `yt-dlp` (YouTube downloader)

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd mp3_generation_player
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install yt-dlp
```

## Usage

### Interactive Mode

Run the script and follow the prompts:

```bash
python3 youtube_downloader.py
```

You'll be prompted to:
1. Enter YouTube URLs (comma-separated)
2. Specify output folder name

### Command-Line Mode

Pass URLs as arguments:

```bash
python3 youtube_downloader.py "https://youtube.com/watch?v=xxx" "https://youtube.com/watch?v=yyy"
```

### Python Module Usage

Import and use programmatically:

```python
from youtube_downloader import download_songs

urls = [
    'https://www.youtube.com/watch?v=xxxxx',
    'https://www.youtube.com/watch?v=yyyyy'
]

download_songs(urls, output_dir='my_playlist')
```

## Output

Downloaded files are saved to the specified folder (default: `my_music/`) with:
- Audio files in best available format (webm, m4a, opus)
- `playlist.m3u` file for easy playback

## Playing Your Playlist

### VLC Media Player
```bash
vlc my_music/playlist.m3u
```

### Other Media Players
Most media players support M3U playlists. Simply open the `playlist.m3u` file with your preferred player.

## Integration with Other Systems

This tool is designed to be modular and can be easily integrated into larger workflows:

### Web Application Integration
```python
from youtube_downloader import download_songs

# In your Flask/Django view
@app.route('/download', methods=['POST'])
def download():
    urls = request.json.get('urls', [])
    files = download_songs(urls, f'user_{user_id}_playlist')
    return jsonify({'status': 'success', 'files': [f.name for f in files]})
```

### Automation & Scheduling
Use with cron jobs or task schedulers to download playlists automatically:
```bash
# Download weekly music compilation
0 0 * * 0 python3 /path/to/youtube_downloader.py $(cat weekly_urls.txt)
```

### API Integration
Wrap the downloader in a REST API using Flask/FastAPI for remote access:
```python
from fastapi import FastAPI
from youtube_downloader import download_songs

app = FastAPI()

@app.post("/download")
async def create_playlist(urls: list[str]):
    files = download_songs(urls, 'api_downloads')
    return {"downloaded": len(files), "location": "api_downloads/"}
```

### Data Pipeline Integration
Integrate with data processing pipelines for audio analysis, transcription, or archival:
```python
import youtube_downloader

# Download, then process
files = youtube_downloader.download_songs(urls, 'audio_data')
for file in files:
    process_audio(file)  # Your custom processing
```

## Notes

- Audio files are downloaded in their native format (no conversion) to avoid requiring ffmpeg
- The tool respects YouTube's terms of service - only download content you have rights to
- Downloaded files are for personal use only

## Troubleshooting

**yt-dlp not found:**
```bash
pip install --upgrade yt-dlp
```

**Permission errors:**
Ensure the output directory is writable or specify a different location.

## License

MIT License - Feel free to use and modify for your projects.

## Contributing

Pull requests welcome! For major changes, please open an issue first.
