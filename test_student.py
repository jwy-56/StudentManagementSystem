import unittest

from student import add_student, delete_student, update_student
from unittest.mock import patch


class TestStudent(unittest.TestCase):

    def test_add_student(self):
        students = []

        new_student = {
    "id": 1004,
    "name": "David",
    "age": 22,
    "major": "Computer Science",
    "score": 90
}
        with patch("builtins.input", side_effect=[
    "1004",
    "David",
    "22",
    "Computer Science",
    "90"
]), patch("student.save_students"):
            add_student(students)
            self.assertEqual(len(students), 1)
            self.assertEqual(students[0]["name"], "David")
            self.assertEqual(students[0]["id"], 1004)




    def test_delete_student(self):
        students = [
            {
                "id": 1004,
                "name": "David",
                "age": 22,
                "major": "Computer Science",
                "score": 90
            }
        ]
        with patch("builtins.input", return_value="1004"), \
             patch("student.save_students"):
            delete_student(students)
            self.assertEqual(len(students), 0)   



    def test_update_student(self):
        students = [
    {
        "id": 1004,
        "name": "David",
        "age": 22,
        "major": "Computer Science",
        "score": 90
    }
]
        with patch("builtins.input", side_effect=[
    "1004",
    "4",
    "95"
]), patch("student.save_students"):
            update_student(students)
            self.assertEqual(students[0]["score"], 95)




if __name__ == "__main__":
    unittest.main()

