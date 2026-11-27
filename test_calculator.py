from calculator import add, calculate_grade


def test_add():
    assert add(5, 3) == 8


def test_calculate_grade():
    assert calculate_grade(92) == "A"
