import json
from datetime import date
from pathlib import Path


FILE = Path(__file__).with_name("expenses.json")


def menu():
    print("\n1. Добавить расход")
    print("2. Все расходы")
    print("3. Удалить расход")
    print("4. По категории")
    print("5. За день")
    print("6. Бюджет на месяц")
    print("7. Статистика по категориям")
    print("0. Выход")
    return input("Выберите пункт: ").strip()


def add(expenses):
    try:
        amount = int(input("Сумма в рублях: "))
    except ValueError:
        print("Введите целое число")
        return
    if amount <= 0:
        print("Сумма должна быть больше нуля")
        return
    category = input("Категория: ").strip() or "Прочее"
    expenses.append({"amount": amount, "category": category, "date": date.today().isoformat()})
    save(expenses)
    print("Расход добавлен")


def show(expenses):
    if not expenses:
        print("Расходов нет")
        return
    for number, item in enumerate(expenses, 1):
        print(f"{number}.", item.get("date", "Без даты"), item["category"], "-", item["amount"], "руб.")
    print("Итого:", total(expenses), "руб.")


def total(expenses):
    return sum(item["amount"] for item in expenses)


def remove(expenses):
    show(expenses)
    if not expenses:
        return
    try:
        number = int(input("Номер записи: "))
    except ValueError:
        print("Нужен номер записи")
        return
    if 1 <= number <= len(expenses):
        if input("Удалить запись? (да/нет): ").strip().lower() == "да":
            expenses.pop(number - 1)
            save(expenses)
            print("Запись удалена")
    else:
        print("Нет такой записи")


def save(expenses):
    with FILE.open("w", encoding="utf-8") as file:
        json.dump(expenses, file, ensure_ascii=False, indent=2)


def load():
    if not FILE.exists():
        return []
    with FILE.open(encoding="utf-8") as file:
        return json.load(file)


def by_category(expenses):
    category = input("Название категории: ").strip()
    result = []
    for item in expenses:
        if item["category"].lower() == category.lower():
            result.append(item)
    show(result)


def by_date(expenses):
    day = input("Дата (ГГГГ-ММ-ДД, Enter — сегодня): ").strip() or date.today().isoformat()
    try:
        day = date.fromisoformat(day).isoformat()
    except ValueError:
        print("Неверная дата")
        return
    show([item for item in expenses if item.get("date") == day])


def monthly_total(expenses):
    month = date.today().isoformat()[:7]
    return total([item for item in expenses if item.get("date", "").startswith(month)])


def budget(expenses):
    spent = monthly_total(expenses)
    print("За этот месяц потрачено:", spent, "руб.")
    try:
        limit = int(input("Бюджет на месяц: "))
    except ValueError:
        print("Введите целое число")
        return
    if limit <= 0:
        print("Бюджет должен быть больше нуля")
        return
    if spent > limit:
        print("Перерасход:", spent - limit, "руб.")
        return
    print("Осталось:", limit - spent, "руб.")


def stats(expenses):
    if not expenses:
        print("Расходов нет")
        return
    sums = {}
    for item in expenses:
        name = item["category"].lower()
        sums[name] = sums.get(name, 0) + item["amount"]
    for name, amount in sums.items():
        print(name, "-", amount, "руб.")
    print("Всего:", total(expenses), "руб.")


def main():
    print("Мои расходы")
    try:
        expenses = load()
    except (OSError, ValueError):
        print("Не удалось прочитать expenses.json. Проверьте файл.")
        return
    while True:
        choice = menu()
        if choice == "1":
            add(expenses)
            continue
        if choice == "2":
            show(expenses)
            continue
        if choice == "3":
            remove(expenses)
            continue
        if choice == "4":
            by_category(expenses)
            continue
        if choice == "5":
            by_date(expenses)
            continue
        if choice == "6":
            budget(expenses)
            continue
        if choice == "7":
            stats(expenses)
            continue
        if choice == "0":
            break
        print("Такого пункта нет")


if __name__ == "__main__":
    main()
