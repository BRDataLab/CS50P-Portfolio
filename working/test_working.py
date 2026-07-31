from working import convert
import pytest

def test_missing_colon():
    assert convert("10 AM to 6 PM") == "10:00 to 18:00"
def test_to_convert_12am():
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
def test_invalid_minutes():
    with pytest.raises(ValueError):
        convert("9:60 AM to 5:60 PM")
def test_invalid_format():
    with pytest.raises(ValueError):
            convert("9 AM - 5 PM")
def test_invalid_format2():
    with pytest.raises(ValueError):
            convert(" 09:00 AM - 17:00 PM")
