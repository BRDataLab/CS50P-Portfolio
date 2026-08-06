from  um import count
import pytest

def test_um():
    assert count("um") == 1

def test_splchar_um():
    assert count("um?") == 1

def test_um_in_sentnce():
    assert count("Um, thanks for the album.") == 1

def test_muktiple_ums():
    assert count("Um, thanks, um...") == 2

def test_um_in_word():
     assert count("Yummy") == 0
