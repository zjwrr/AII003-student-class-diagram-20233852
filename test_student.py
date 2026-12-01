# Test cases for the Student class (student.py)
# Uses Python's built-in unittest module, so nothing needs to be installed.
# Run with:  python -m unittest test_student.py -v

import unittest
from student import Student


class TestStudent(unittest.TestCase):

    # setUp runs before EVERY test, so each test gets a fresh student
    def setUp(self):
        self.student = Student("20231001", "Ali Hassan",
                               "ali.hassan@neu.edu.tr", "Computer Engineering")

    # ---------- Constructor ----------

    # Test case 1: the constructor stores the values we gave it
    def test_constructor_sets_attributes(self):
        self.assertEqual(self.student.get_student_id(), "20231001")
        self.assertEqual(self.student.get_name(), "Ali Hassan")
        self.assertEqual(self.student.get_email(), "ali.hassan@neu.edu.tr")
        self.assertEqual(self.student.get_department(), "Computer Engineering")

    # Test case 2: a new student starts with GPA 0.0 and no courses
    def test_new_student_defaults(self):
        self.assertEqual(self.student.get_gpa(), 0.0)
        self.assertEqual(self.student.get_courses(), [])

    # Test case 3: student_count goes up by 1 for each new object
    # (we compare before/after because the count is shared by all tests)
    def test_student_count_increases(self):
        before = Student.get_student_count()
        Student("20231002", "Sara Ahmed", "sara@neu.edu.tr", "Software Engineering")
        self.assertEqual(Student.get_student_count(), before + 1)

    # ---------- Setters ----------

    # Test case 4: setters change the values
    def test_setters(self):
        self.student.set_name("Ali H.")
        self.student.set_email("ali.h@neu.edu.tr")
        self.student.set_department("Software Engineering")
        self.assertEqual(self.student.get_name(), "Ali H.")
        self.assertEqual(self.student.get_email(), "ali.h@neu.edu.tr")
        self.assertEqual(self.student.get_department(), "Software Engineering")

    # ---------- GPA ----------

    # Test case 5: a valid GPA is saved
    def test_update_gpa_valid(self):
        self.student.update_gpa(3.45)
        self.assertEqual(self.student.get_gpa(), 3.45)

    # Test case 6: the limits 0.0 and 4.0 are allowed (boundary values)
    def test_update_gpa_boundaries(self):
        self.student.update_gpa(4.0)
        self.assertEqual(self.student.get_gpa(), 4.0)
        self.student.update_gpa(0.0)
        self.assertEqual(self.student.get_gpa(), 0.0)

    # Test case 7: an invalid GPA is rejected and the old GPA stays
    def test_update_gpa_invalid(self):
        self.student.update_gpa(3.0)
        self.student.update_gpa(5.0)     # too high
        self.student.update_gpa(-1.0)    # too low
        self.assertEqual(self.student.get_gpa(), 3.0)

    # ---------- Courses ----------

    # Test case 8: enrolling adds the course
    def test_enroll_course(self):
        self.student.enroll_course("AII409 OOP II")
        self.assertIn("AII409 OOP II", self.student.get_courses())

    # Test case 9: enrolling in the same course twice doesn't duplicate it
    def test_enroll_same_course_twice(self):
        self.student.enroll_course("AII409 OOP II")
        self.student.enroll_course("AII409 OOP II")
        self.assertEqual(self.student.get_courses().count("AII409 OOP II"), 1)

    # Test case 10: dropping an enrolled course removes it and returns True
    def test_drop_course(self):
        self.student.enroll_course("AII406 System Programming")
        result = self.student.drop_course("AII406 System Programming")
        self.assertTrue(result)
        self.assertNotIn("AII406 System Programming", self.student.get_courses())

    # Test case 11: dropping a course the student doesn't have returns False
    def test_drop_course_not_enrolled(self):
        self.assertFalse(self.student.drop_course("AII003"))

    # ---------- Encapsulation ----------

    # Test case 12: private attributes can't be accessed from outside the class
    def test_private_attribute(self):
        with self.assertRaises(AttributeError):
            print(self.student.__gpa)


if __name__ == "__main__":
    unittest.main()
