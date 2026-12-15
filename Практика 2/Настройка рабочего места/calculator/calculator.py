"""Калькулятор для выполнения арифметических операций."""


def add_numbers(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def subtract(a, b):
    """Возвращает разность двух чисел."""
    return a - b


def multiply(a, b):
    """Возвращает произведение двух чисел."""
    return a * b


def divide(a, b):
    """Возвращает частное двух чисел или сообщение об ошибке."""
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b


if __name__ == "__main__":
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    operation = input("Введите операцию (+, -, *, /): ")

    if operation == "+":
        print(add_numbers(a, b))
    elif operation == "-":
        print(subtract(a, b))
    elif operation == "*":
        print(multiply(a, b))
    elif operation == "/":
        print(divide(a, b))
