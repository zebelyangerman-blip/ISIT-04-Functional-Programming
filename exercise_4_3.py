"""Практическое задание 4.3. Два аргумента функции."""

students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]
marks = [1, 3, 4, 4, 3]


def get_marks(students, marks):
    """Вывести имя и соответствующую ему по позиции оценку."""
    if len(students) != len(marks):
        raise ValueError("Количество студентов и оценок должно совпадать.")
    for name, mark in zip(students, marks):
        print(f"{name} - {mark}")


if __name__ == "__main__":
    get_marks(students, marks)
