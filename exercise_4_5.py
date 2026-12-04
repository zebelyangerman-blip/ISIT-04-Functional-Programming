"""Практическое задание 4.5. Рекурсивный поиск минимальной оценки."""

marks = [1, 5, 4, 5, 3]


def get_marks(marks):
    """Найти минимум непустого учебного списка с помощью рекурсии."""
    if not marks:
        raise ValueError("В пустом списке нет минимальной оценки.")
    if len(marks) == 1:
        return marks[0]
    previous_min = get_marks(marks[:-1])
    return min(previous_min, marks[-1])


if __name__ == "__main__":
    print(get_marks(marks))
