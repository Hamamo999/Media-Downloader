import validators
import sys
import yt_dlp

"""
Project Title: MediaDown
Name: Mohamed Mosaad Hamamo
GitHub Username: [Hamamo999]
edX Username: Mohamed_Hamamo
City and Country: [Kafr El Sheikh], Egypt
Date: July 28, 2026
"""

def main():
    url = input("URL: ").strip()
    if validate_url(url) is False:
        sys.exit("Invalid Url Format")
    print(get_media_info(url))
    print("\nSelect Quality:")
    print(
        "1. High Quality\n"
        "2. Low Quality\n"
        "3. Audio Only"
    )
    while True:
        choice = input("Enter your choice: ").strip()
        if choice not in ['1', '2', '3']:
            print("Enter a Number from the choices(1, 2, 3)")
        else:
            break
    download_media(url, choice)

def validate_url(url):
    if validators.url(url):
        return True
    return False

def get_media_info(url):
    ydl_opts = {}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download= False)
            return info.get('title')
    except Exception:
        return None

def download_media(url, quality):
    format_choice = 'bestvideo+bestaudio/best'
    if quality == '3':
        format_choice = 'bestaudio/best'
    elif quality == '2':
        format_choice = 'worstvideo+worstaudio/worst'


    ydl_opts = {
        'outtmpl': '%(title)s.%(ext)s',
        'format' : format_choice
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return True
    except Exception:
        return False

if __name__ == "__main__":
    main()
