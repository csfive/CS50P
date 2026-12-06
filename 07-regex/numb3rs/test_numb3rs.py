from numb3rs import validate


def test_valid_ips():
    assert validate("0.0.0.0")
    assert validate("127.0.0.1")
    assert validate("192.168.1.1")
    assert validate("255.255.255.255")


def test_out_of_range():
    assert not validate("275.3.6.28")
    assert not validate("255.256.256.256")
    assert not validate("1.2.3.1000")
    assert not validate("-1.0.0.1")


def test_invalid_format_and_leading_zeros():
    assert not validate("192.168.001.1")
    assert not validate("01.02.03.04")
    assert not validate("10.0.10")
    assert not validate("192.168.1.1.1")
    assert not validate("cat")
