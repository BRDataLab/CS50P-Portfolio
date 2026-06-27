import pytest
from  bank import value


def test_hello():
    assert value("hello, world") == "$0"
    assert value("Hello! Newman") == "$0"

def test_h():
    assert value("Hi there") == "$20"
    assert value("How you doing?") == "$20"
def test_other():
    assert value("goodbye, world!") == "$100"
    assert value("Yes, hello") == "$100"
    assert value("What's happening?") == "$100"

