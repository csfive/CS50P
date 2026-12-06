from plates import is_valid


def test_length():
    assert is_valid("AA")
    assert is_valid("ABCDEF")
    assert not is_valid("H")
    assert not is_valid("OUTATIME")


def test_start_letters():
    assert is_valid("CS50")
    assert not is_valid("A2")
    assert not is_valid("123456")
    assert not is_valid("05")


def test_numbers():
    assert is_valid("ECTO88")
    assert not is_valid("CS05")
    assert not is_valid("AAA022")
    assert not is_valid("CS50P")


def test_alphanumeric():
    assert not is_valid("PI3.14")
    assert not is_valid("CS 50")
    assert not is_valid("ABC?!")
