# Media Downloader
#### Video Demo: [https://youtu.be/oBd_3LnHGgk](https://youtu.be/oBd_3LnHGgk)
#### Description:
This project is a command-line interface (CLI) application built with Python that allows users to download media (videos and audio) from various platforms like YouTube, TikTok, and more.

The application prompts the user for a media URL, validates it, and provides a menu to select the desired download quality:
1. High Quality (Best Video + Best Audio)
2. Low Quality (Data Saver)
3. Audio Only (Music/Podcasts)

### Features:
- **URL Validation:** Uses the `validators` library to ensure the user inputs a proper web address before processing, preventing unnecessary errors.
- **Media Information Retrieval:** Utilizes `yt-dlp` to fetch and display the media title without downloading it first.
- **Flexible Downloading:** Integrates `yt-dlp` to handle the actual downloading process, dynamically adjusting the format based on user preference.
- **Error Handling:** Built-in `while` loops and `try-except` blocks ensure the program doesn't crash if the user inputs invalid choices or if a broken link is provided.

### Files:
- `project.py`: Contains the main logic, including `validate_url`, `get_media_info`, and `download_media` functions.
- `test_project.py`: Contains `pytest` functions ensuring the logic works flawlessly, specifically testing against invalid inputs and broken URLs without performing actual heavy downloads.
- `requirements.txt`: Lists the external dependencies required to run the project.

### How to Run:
1. Install the requirements: `pip install -r requirements.txt`
2. Run the program: `python project.py`
3. Enter a valid media URL and choose your preferred quality.
