"""Тестирование функций калькулятора."""

from calculator import add_numbers


def test_add_numbers():
    """Проверяет корректность сложения двух чисел."""
    assert add_numbers(2, 3) == 5
    assert add_numbers(-2, 3) == 1
    assert add_numbers(0, 0) == 0
