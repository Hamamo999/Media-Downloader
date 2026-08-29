import pytest
from project import validate_url, get_media_info, download_media

def test_validate_url():
    assert validate_url("Mohamed mosaad") == False
    assert validate_url("https://www.tiktok.com/@cs50/video/7662054660420799775?is_from_webapp=1&sender_device=pc&web_id=7667275553803732501") == True

def test_get_media_info():
    assert get_media_info("https://www.youtube.com/watch?v=invalid_video_id_000") == None


def test_download_media():
    assert download_media("https://www.tiktok.com/@user/video/0000000000", '1') == False
