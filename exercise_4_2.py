"""Практическое задание 4.2. Локальная и глобальная переменные."""

students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]


def get_students():
    """Обработать локальный список, не меняя глобальную переменную students."""
    students = ["Ilya", "Vika", "Andrew", "Lisa", "Vlad"]
    for name in students:
        if len(name) == 4:
            print(name)
    return "Успешно"


if __name__ == "__main__":
    before = students.copy()
    print(get_students())
    print("Глобальный список после вызова:", students)
    print("Глобальный список не изменился:", students == before)
