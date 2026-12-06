from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("Hello, Newman") == 0


def test_h_greeting():
    assert value("hi") == 20
    assert value("How you doing?") == 20


def test_other_greeting():
    assert value("What's happening?") == 100
    assert value("What's up?") == 100
    assert value("123") == 100
