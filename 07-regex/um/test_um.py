from um import count


def test_word_boundaries():
    assert count("hello world") == 0
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umum") == 0


def test_case_insensitivity():
    assert count("um") == 1
    assert count("UM") == 1
    assert count("Um, thanks for the album.") == 1


def test_punctuation_and_multiple():
    assert count("um?") == 1
    assert count("hello, um, world") == 1
    assert count("um um um") == 3
    assert count("Um, thanks, um...") == 2
