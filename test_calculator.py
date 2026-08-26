from calculator import add

def test_add():
    assert add(5, 5) == 10

def test_second_add():
    assert add(-1, 1) == 0