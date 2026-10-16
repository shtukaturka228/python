def menu():
    print("0. Выход")
    return input("Выберите пункт: ").strip()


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
