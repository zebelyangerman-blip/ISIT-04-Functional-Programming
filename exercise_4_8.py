"""Практическое задание 4.8. Генератор списка (list comprehension)."""

marks = [5, 4, 5, 3, 4]


def decrease_marks(marks):
    """Получить новый список, вычитая ровно один балл из каждой оценки."""
    new_marks = [mark - 1 for mark in marks]
    return new_marks


if __name__ == "__main__":
    new_marks = decrease_marks(marks)
    print(new_marks)
