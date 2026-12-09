import unittest

from src.main import StudentDirectory
from src.student import Student


class StudentDirectoryTests(unittest.TestCase):
    def setUp(self):
        self.directory = StudentDirectory()
        self.student = Student("SV001", "An Nguyễn", 20, "K20")
        self.directory.add_student(self.student)

    def test_search_by_id_and_name(self):
        self.assertEqual(self.directory.search_students(" sv001 "), [self.student])
        self.assertEqual(self.directory.search_students("NGUYỄN"), [self.student])

    def test_search_for_unknown_or_empty_term(self):
        self.assertEqual(self.directory.search_students("SV999"), [])
        self.assertEqual(self.directory.search_students(" "), [])

    def test_reject_duplicate_id(self):
        with self.assertRaises(ValueError):
            self.directory.add_student(Student(" sv001 ", "Bình Trần", 21, "K21"))
        self.assertEqual(len(self.directory.students), 1)


if __name__ == "__main__":
    unittest.main()
