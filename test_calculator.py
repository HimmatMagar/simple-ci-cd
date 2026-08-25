from calculator import add, subtract

def test_add():
    assert add(5, 5) == 10

def test_second_add():
    assert add(-1, 1) == 0

def test_subtract():
    assert subtract(5, 2) == 3

def test_second_subtract():
    assert subtract(-1, -1) == 0