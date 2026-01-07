import spotipy
from spotipy.oauth2 import SpotifyOAuth
import yt_dlp
import sys

def progress_hook(d):
    if d['status'] == 'downloading':
        total = d.get('total_bytes') or d.get('total_bytes_estimate')
        downloaded = d.get('downloaded_bytes', 0)
        if total:
            percent = downloaded / total * 100
            sys.stdout.write(f"\rDownloading... {percent:.2f}%")
            sys.stdout.flush()
    elif d['status'] == 'finished':
        print("\nDownload completed!")


scope = "playlist-read-private playlist-read-collaborative"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="", ## your client_id
    client_secret="", ## your client secret_id
    redirect_uri="http://localhost:8888/callback", ## example
    scope=scope
))

PLAYLIST_ID = ""  # just the playlist ID, not the whole URL

results = sp.playlist_items(PLAYLIST_ID)
songs = []

while results:
    for item in results["items"]:
        track = item["track"]
        if track:
            name = track["name"]
            artists = ", ".join(a["name"] for a in track["artists"])
            songs.append(f"{name} — {artists}")

    if results["next"]:
        results = sp.next(results)
    else:
        break

#print("Total songs:", len(songs))
#for s in songs:
 #   print(s)

urls = []
for s in songs:
    keyword = s
    search_query = f"ytsearch1:{keyword}"  # '1' means top 1 result

    ydl_opts = {
        'quiet': True,        # suppress most output
        'skip_download': True # don't download anything
    }
    url = ""
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(search_query, download=False)
        url = info['entries'][0]['webpage_url']
        print(url)
        urls.append(url)

    ydl_opts = {
        'format': 'bestaudio/best',
        'progress_hooks': [progress_hook],
        'outtmpl': '%(title)s.%(ext)s',  # file name template
        'quiet': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',  # <-- set bitrate to 320 kbps
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(url)
