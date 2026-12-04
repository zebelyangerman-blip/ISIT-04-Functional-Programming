"""Проверки требований и граничных случаев практик 4.1–4.8."""

import contextlib
import io
import unittest
from unittest.mock import patch

import exercise_4_1 as p41
import exercise_4_2 as p42
import exercise_4_3 as p43
import exercise_4_4 as p44
import exercise_4_5 as p45
import exercise_4_6 as p46
import exercise_4_7 as p47
import exercise_4_8 as p48


def capture(function, *args):
    stream = io.StringIO()
    with contextlib.redirect_stdout(stream):
        result = function(*args)
    return result, stream.getvalue()


class Module04Tests(unittest.TestCase):
    def test_4_1_source_example(self):
        self.assertEqual(capture(p41.get_name), ("Успешно", "Timur\nVasya\nKatya\n"))

    def test_4_1_exact_length_boundary(self):
        with patch.object(p41, "students", ["ABCD", "ABCDE", "ABCDEF"]):
            self.assertEqual(capture(p41.get_name), ("Успешно", "ABCDE\n"))

    def test_4_1_empty_list(self):
        with patch.object(p41, "students", []):
            self.assertEqual(capture(p41.get_name), ("Успешно", ""))

    def test_4_2_local_values(self):
        self.assertEqual(capture(p42.get_students), ("Успешно", "Ilya\nVika\nLisa\nVlad\n"))

    def test_4_2_does_not_rebind_or_modify_global(self):
        original = p42.students
        before = original.copy()
        capture(p42.get_students)
        self.assertIs(p42.students, original)
        self.assertEqual(p42.students, before)

    def test_4_3_source_example(self):
        result, output = capture(p43.get_marks, p43.students, p43.marks)
        self.assertIsNone(result)
        self.assertEqual(output, "Ilya - 1\nGalina - 3\nTimur - 4\nVasya - 4\nKatya - 3\n")

    def test_4_3_duplicate_names_keep_own_marks(self):
        self.assertEqual(capture(p43.get_marks, ["Ilya", "Ilya"], [3, 5])[1], "Ilya - 3\nIlya - 5\n")

    def test_4_3_empty_lists(self):
        self.assertEqual(capture(p43.get_marks, [], []), (None, ""))

    def test_4_3_different_lengths(self):
        with self.assertRaisesRegex(ValueError, "Количество"):
            p43.get_marks(["Ilya"], [])
        with self.assertRaisesRegex(ValueError, "Количество"):
            p43.get_marks([], [5])

    def test_4_4_student_present(self):
        self.assertIs(p44.get_students(), p44.students)

    def test_4_4_student_absent(self):
        with patch.object(p44, "students", ["Ilya", "Galina"]):
            self.assertIsNone(p44.get_students())

    def test_4_4_empty_list(self):
        with patch.object(p44, "students", []):
            self.assertIsNone(p44.get_students())

    def test_4_5_source_example(self):
        self.assertEqual(p45.get_marks(p45.marks), 1)

    def test_4_5_single_element(self):
        self.assertEqual(p45.get_marks([4]), 4)

    def test_4_5_minimum_at_each_position(self):
        for marks in ([1, 3, 5], [5, 1, 3], [5, 3, 1], [2, 2, 2]):
            with self.subTest(marks=marks):
                before = marks.copy()
                self.assertEqual(p45.get_marks(marks), min(marks))
                self.assertEqual(marks, before)

    def test_4_5_empty_list_rejected(self):
        with self.assertRaisesRegex(ValueError, "пустом"):
            p45.get_marks([])

    def test_4_6_source_example(self):
        self.assertEqual(capture(p46.get_students), ("Успешно", "Galina\n"))

    def test_4_6_empty_and_no_matches(self):
        for names in ([], ["Ilya", "Timur"], ["Katya"]):
            with self.subTest(names=names), patch.object(p46, "students", names):
                self.assertEqual(capture(p46.get_students), ("Успешно", ""))

    def test_4_6_length_boundary_and_order(self):
        with patch.object(p46, "students", ["ABCDE", "ABCDEF", "ABCDEFG", "ABCD"]):
            self.assertEqual(capture(p46.get_students), ("Успешно", "ABCDEF\nABCDEFG\n"))

    def test_4_6_single_match(self):
        with patch.object(p46, "students", ["Galina"]):
            self.assertEqual(capture(p46.get_students), ("Успешно", "Galina\n"))

    def test_4_6_negative_index_rejected(self):
        with self.assertRaisesRegex(ValueError, "отрицательным"):
            p46.get_students(-1)

    def test_4_6_docstring(self):
        self.assertIn("Рекурсивно", p46.get_students.__doc__)
        self.assertIn("Пустой список", p46.get_students.__doc__)

    def test_4_7_source_example(self):
        self.assertEqual(p47.sort_students(p47.students), ["Galina", "Ilya", "Katya", "Timur", "Vasya"])

    def test_4_7_empty_and_duplicates(self):
        self.assertEqual(p47.sort_students([]), [])
        self.assertEqual(p47.sort_students(["Z", "A", "A"]), ["A", "A", "Z"])

    def test_4_7_does_not_modify_original(self):
        names = ["Z", "A"]
        result = p47.sort_students(names)
        self.assertEqual(names, ["Z", "A"])
        self.assertIsNot(result, names)

    def test_4_8_source_example(self):
        self.assertEqual(p48.decrease_marks(p48.marks), [4, 3, 4, 2, 3])

    def test_4_8_empty_and_boundary(self):
        self.assertEqual(p48.decrease_marks([]), [])
        self.assertEqual(p48.decrease_marks([1, 2, 5]), [0, 1, 4])

    def test_4_8_creates_new_list(self):
        marks = [5, 3]
        result = p48.decrease_marks(marks)
        self.assertEqual(marks, [5, 3])
        self.assertIsNot(result, marks)


if __name__ == "__main__":
    unittest.main()
