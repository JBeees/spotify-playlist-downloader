# Spotify Playlist to MP3 Downloader

This project fetches tracks from a Spotify playlist and downloads the corresponding audio from YouTube as MP3 files using `yt-dlp`.

⚠️ **Disclaimer**  
This project is for educational and personal use only. Downloading copyrighted content may violate YouTube’s Terms of Service and local copyright laws. The author does not encourage misuse.

---

## Features

- Read tracks from **private or collaborative Spotify playlists**
- Automatically search each track on YouTube
- Download **best available audio**
- Convert audio to **MP3 (320 kbps)** using FFmpeg
- Show download progress in the terminal

---

## Requirements

### System Requirements
- Python **3.9+**
- `ffmpeg` installed and available in `PATH`

Install ffmpeg (Linux/Debian/Ubuntu):
```bash
sudo apt install ffmpeg -y
```

## Python Dependencies

Install required packages:
```bash
pip install spotipy yt-dlp
```
## Spotify API Setup

This script requires Spotify API credentials to access playlist metadata.

### 1. Create a Spotify App

1. Go to the Spotify Developer Dashboard:  
   https://developer.spotify.com/dashboard
2. Create a new application
3. Copy the following credentials:
   - **Client ID**
   - **Client Secret**
---

### 2. Configure Redirect URI

In your Spotify app settings, add the following Redirect URI:
```
http://localhost:8888/callback
```
## Configuration
Edit the following section in the script:
```py
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="YOUR_CLIENT_ID",
    client_secret="YOUR_CLIENT_SECRET",
    redirect_uri="http://localhost:8888/callback",
    scope=scope
))
```
Set your playlist ID:
```py
PLAYLIST_ID = "YOUR_PLAYLIST_ID"
```
## Usage
Run the script:
```py
python main.py
```
### First Run
- Your browser will open automatically
- Log in to Spotify
- Grant requested permissions
- Authentication token will be cached locally
### Output

- MP3 files are saved in the current directory
- Filename is based on the YouTube video title
- Audio quality: 320 kbps MP3

## Notes & Limitations

- YouTube search results may not always match the exact song
- Some tracks may fail due to:
    - Region restrictions
    - Video removal
    - Network issues
- No automatic filename sanitization is applied
- No retry logic for failed downloads

## Legal Notice

This project does not download audio from Spotify.
It uses Spotify only for metadata, and YouTube as the audio source.

Use responsibly.
