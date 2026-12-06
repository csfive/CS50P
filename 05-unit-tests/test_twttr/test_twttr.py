from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"
    assert shorten("aeiou") == ""


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("AEIOU") == ""


def test_mixed_and_symbols():
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("CS50") == "CS50"
    assert shorten("") == ""
