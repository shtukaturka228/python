"""Определение попадания участника в тройку победителей."""


def check_winners(scores, student_score):
    """Проверяет, входит ли участник в тройку победителей."""
    scores = sorted(scores, reverse=True)

    if student_score in scores[:3]:
        print("Вы в тройке победителей!")
    else:
        print("Вы не попали в тройку победителей.")


scores = list(map(int, input("Введите баллы участников: ").split(",")))
student_score = int(input("Введите свои баллы: "))

check_winners(scores, student_score)
