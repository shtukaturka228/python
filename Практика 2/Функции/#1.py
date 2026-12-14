def language(text):
    for letter in text.lower():
        if letter in "абвгдеёжзийклмнопрстуфхцчшщъыьэюя":
            return "ru"
    return "en"


def shifr(text, sdvig):
    if language(text) == "ru":
        alf = "абвгдеёжзийклмнопрстуфхцчшщъыьэюя"
    else:
        alf = "abcdefghijklmnopqrstuvwxyz"

    result = ""

    for letter in text:
        if letter.lower() in alf:
            index = alf.index(letter.lower())
            new_index = (index + sdvig) % len(alf)
            new_letter = alf[new_index]

            if letter.isupper():
                new_letter = new_letter.upper()

            result += new_letter
        else:
            result += letter

    return result


text = input("Введите текст: ")
sdvig = int(input("Введите сдвиг: "))
mode = input("Зашифровать (1) или расшифровать (2): ")

if mode == "1":
    print(shifr(text, sdvig))
elif mode == "2":
    print(shifr(text, -sdvig))