def menu():
    print("0. Выход")
    return input("Выберите пункт: ").strip()


def add(expenses):
    amount = int(input("Сумма в рублях: "))
    expenses.append({"amount": amount})


def main():
    print("Мои расходы")
    expenses = []
    while True:
        choice = menu()
        if choice == "0":
            break
        print("Такого пункта нет")


if __name__ == "__main__":
    main()
