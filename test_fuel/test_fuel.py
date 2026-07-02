import pytest
from fuel import convert
from fuel import gauge

def test_conversion():
    assert convert("3/4") == 75
    assert convert("1/4") == 25
    assert convert("4/4") == 100


def test_x_not_int():
    with pytest.raises(ValueError):
        convert("0.1/4")
    with pytest.raises(ValueError):
        convert("a/4")
def test_y_not_int():
    with pytest.raises(ValueError):
        convert("1/0.4")
def test_x_greater_than_y():
    with pytest.raises(ValueError):
        convert("16/4")
def test_negetive_fract():
    with pytest.raises(ValueError):
        convert("-1/2")
def test_y_is_zero():
    with pytest.raises(ZeroDivisionError):
        convert("16/0")
def test_x_y_is_zero():
    with pytest.raises(ZeroDivisionError):
        convert("0/0")


def test_gauge_empty():
    assert gauge(1) == "E"
    assert gauge(0) == "E"
def test_gauge_F():
    assert gauge(100) == "F"
    assert gauge(99) == "F"
def test_gauge():
    assert gauge(50) == "50%"
    assert gauge(91) == "91%"
