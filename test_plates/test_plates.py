import pytest
from plates import is_valid

def test_min_letters_and_Strts_alph():
    assert is_valid("CS50") == True
def test_not_start_with_zero():
    assert is_valid("CS05") == False
def test_not_end_with_alph():
    assert is_valid("CS50P") == False
def test_no_spl_chars():
    assert is_valid("PI3.14") == False
def test_max_letters_six():
    assert is_valid("OUTATIME") == False
