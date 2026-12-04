"""Практическое задание 4.7. Сортировка с lambda-функцией."""

students = ["Ilya", "Galina", "Timur", "Vasya", "Katya"]


def sort_students(students):
    """Вернуть новый список; ключ сортировки — само имя студента."""
    sorted_students = sorted(students, key=lambda name: name)
    return sorted_students


if __name__ == "__main__":
    sorted_students = sort_students(students)
    print(sorted_students)
