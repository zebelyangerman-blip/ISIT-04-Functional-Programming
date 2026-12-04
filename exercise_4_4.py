"""Практическое задание 4.4. Возврат значения по условию."""

students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]


def get_students():
    """Вернуть список, если в нём есть Vasya (Вася в примере задания)."""
    if "Vasya" in students:
        return students
    return None


if __name__ == "__main__":
    print(get_students())
