from twttr import shorten
import pytestcode

def test_missing_letter_a():
    assert shorten("branch") == "brnch"
def test_missing_letter_e():
    assert shorten("clever") == "clvr"
def test_missing_letter_i():
    assert shorten("print") == "prnt"
def test_missing_letter_o():
    assert shorten("storm") == "strm"
def test_missing_letter_u():
    assert shorten("bunch") == "bnch"
def test_no_vowls():
    assert shorten("rhythm") == "rhythm"
def test_all_vowls():
    assert shorten("AaEeIiOoUu") == ""
def test_shorten_uppercase():
     assert shorten("Twitter") == "Twttr"
     assert shorten("PythoN50!") == "PythN50!"
def test_missing_uppercase_a():
    assert shorten("brAnch") == "brnch"
def test_missing_uppercase_e():
    assert shorten("clEver") == "clvr"
def test_missing_uppercase_i():
    assert shorten("prInt") == "prnt"
def test_missing_uppercase_o():
    assert shorten("stOrm") == "strm"
def test_missing_uppercase_u():
    assert shorten("bUnch") == "bnch"
