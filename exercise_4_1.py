"""Практическое задание 4.1. Именная функция."""

students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]


def get_name():
    """Вывести имена из пяти символов и вернуть строку «Успешно»."""
    for name in students:
        if len(name) == 5:
            print(name)
    return "Успешно"


if __name__ == "__main__":
    print(get_name())
