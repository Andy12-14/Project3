import yt_dlp
import imageio_ffmpeg
import os

def download_youtube_video(url, output_path):
    ydl_opts = {
        'outtmpl': "videos/%(title)s.%(ext)s",
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'merge_output_format': 'mp4',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == "__main__":
    url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    output_path = "downloaded_video.mp4"
    download_youtube_video(url, output_path)