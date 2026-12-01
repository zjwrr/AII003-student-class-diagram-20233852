# AII003 - Student Class Diagram to Python Code

This repo maps a UML class diagram of a `Student` class into Python code.

## Class Diagram

```mermaid
classDiagram
    class Student {
        -student_id : str
        -name : str
        -email : str
        -department : str
        -gpa : float
        -courses : list
        +student_count : int$
        +__init__(student_id, name, email, department)
        +get_student_id() str
        +get_name() str
        +get_email() str
        +get_department() str
        +get_gpa() float
        +get_courses() list
        +get_student_count() int$
        +set_name(name) None
        +set_email(email) None
        +set_department(department) None
        +update_gpa(gpa) None
        +enroll_course(course) None
        +drop_course(course) bool
        +display_info() None
    }
```

## How the diagram maps to the code

| UML | Python |
|---|---|
| Class box `Student` | `class Student:` |
| `-` private attribute | attribute with double underscore, e.g. `self.__gpa` |
| `+` public method | normal method, e.g. `def enroll_course(self, course)` |
| Static (underlined / `$`) | class variable `student_count` and `@staticmethod get_student_count()` |
| Constructor | `__init__` |

- All attributes are private, so other code has to use the getters and setters (encapsulation).
- There is no setter for `student_id` because a student's ID shouldn't change.
- `update_gpa()` only accepts values between 0.0 and 4.0.
- `enroll_course()` doesn't add the same course twice.

## Files

- `student.py`: the `Student` class, plus a test part at the bottom that creates two students and tries every method
- `test_student.py`: unit test cases for the `Student` class (see Testing below)

## How to run

```
python student.py
```

## Output

```
Ali Hassan is already enrolled in AII003 Principles of Software Engineering
Invalid GPA: 5.0 (must be 0.0 - 4.0)
Dropped AII406: True

ID: 20231001
Name: Ali Hassan
Email: ali.hassan@neu.edu.tr
Department: Computer Engineering
GPA: 3.45
Courses: ['AII003 Principles of Software Engineering']
---------------------------
ID: 20231002
Name: Sara Ahmed
Email: sara.a@neu.edu.tr
Department: Software Engineering
GPA: 3.8
Courses: ['AII003 Principles of Software Engineering']
---------------------------
Total students: 2
Can't access s1.__gpa directly, use s1.get_gpa() instead: 3.45
```

## Testing

`test_student.py` uses Python's built-in `unittest` module, so nothing needs to be installed. `setUp()` runs before every test and creates a fresh `Student` object, so the tests don't affect each other.

| # | Test case | What it checks |
|---|---|---|
| 1 | `test_constructor_sets_attributes` | the constructor stores ID, name, email and department |
| 2 | `test_new_student_defaults` | a new student starts with GPA 0.0 and no courses |
| 3 | `test_student_count_increases` | `student_count` goes up by 1 for each new student |
| 4 | `test_setters` | `set_name`, `set_email` and `set_department` change the values |
| 5 | `test_update_gpa_valid` | a valid GPA (3.45) is saved |
| 6 | `test_update_gpa_boundaries` | the limits 0.0 and 4.0 are accepted |
| 7 | `test_update_gpa_invalid` | 5.0 and -1.0 are rejected and the old GPA stays |
| 8 | `test_enroll_course` | enrolling adds the course |
| 9 | `test_enroll_same_course_twice` | the same course isn't added twice |
| 10 | `test_drop_course` | dropping an enrolled course removes it and returns `True` |
| 11 | `test_drop_course_not_enrolled` | dropping a course the student doesn't have returns `False` |
| 12 | `test_private_attribute` | private attributes can't be accessed from outside the class |

Run the tests:

```
python -m unittest test_student.py -v
```

Result:

```
Ran 12 tests in 0.001s

OK
```
