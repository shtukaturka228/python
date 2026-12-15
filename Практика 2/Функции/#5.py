"""Преобразование арабских чисел в римские и обратно."""

rim = {
    "M": 1000, "CM": 900, "D": 500, "CD": 400,
    "C": 100, "XC": 90, "L": 50, "XL": 40,
    "X": 10, "IX": 9, "V": 5, "IV": 4, "I": 1
}


def to_rim(n):
    """Преобразует арабское число в римское."""
    result = ""

    for key in rim:
        while n >= rim[key]:
            result += key
            n -= rim[key]

    return result


def to_number(r):
    """Преобразует римское число в арабское."""
    result = rim[r[-1]]

    for i in range(len(r) - 2, -1, -1):
        if rim[r[i]] >= rim[r[i + 1]]:
            result += rim[r[i]]
        else:
            result -= rim[r[i]]

    return result


mode = input("В римские (1) или в обычные (2): ")

if mode == "1":
    n = int(input("Введите число: "))
    print(to_rim(n))
elif mode == "2":
    r = input("Введите римское число: ").upper()
    print(to_number(r))
