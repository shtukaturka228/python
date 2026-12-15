"""Генерация паролей с заданными параметрами."""

import random


def password(length, symbols):
    """Генерирует пароль заданной длины из выбранных символов."""
    result = ""

    for i in range(length):
        result += random.choice(symbols)

    return result


length = int(input("Длина пароля: "))
lower = input("Строчные буквы (да/нет): ")
upper = input("Заглавные буквы (да/нет): ")
special = input("Спецсимволы (да/нет): ")
digits = input("Цифры (да/нет): ")

symbols = ""

if lower == "да":
    symbols += "abcdefghijklmnopqrstuvwxyz"

if upper == "да":
    symbols += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

if special == "да":
    symbols += "!@#$%^&*"

if digits == "да":
    symbols += "0123456789"

print("Ваш пароль:", password(length, symbols))
