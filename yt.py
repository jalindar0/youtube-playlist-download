import yt_dlp
import os

def download_playlist_1080p(playlist_url):
    # Create Downloads directory if it doesn't exist
    os.makedirs("Downloads", exist_ok=True)
    
    # yt-dlp options for 1080p playlist download
    ydl_opts = {
        'format': 'bestvideo[height<=1080]+bestaudio/best[height<=1080]',  # 1080p video + best audio
        'outtmpl': 'Downloads/%(playlist)s/%(playlist_index)02d - %(title)s.%(ext)s',  # Organized folder structure
        'merge_output_format': 'mp4',  # Merge to MP4
        'writesubtitles': False,  # Skip subtitles to save space
        'writeinfojson': False,   # Skip metadata JSON
        'ignoreerrors': True,     # Continue on errors
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Starting download of playlist: {playlist_url}")
            ydl.download([playlist_url])
        print("Download completed! Check the 'Downloads' folder.")
    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    playlist_url = input("Enter YouTube playlist URL: ").strip()
    if playlist_url:
        download_playlist_1080p(playlist_url)
    else:
        print("No URL provided.")
