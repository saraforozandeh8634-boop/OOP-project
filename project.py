class Person:

    def __init__(self, name: str, national_id: str, age: int):
        self.name = name
        self.national_id = national_id
        self.age = age

    def show_info(self):
        return f"Name: {self.name} | National ID: {self.national_id} | Age: {self.age}"

    # Dunder Methods
    def __str__(self):
        return self.show_info()

    def __repr__(self):
        return f"Person(name={self.name!r}, national_id={self.national_id!r}, age={self.age})"

    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return self.national_id == other.national_id


class Course:

    # Class Variable
    total_courses = 0

    def __init__(self, code: str, name: str, units: int):
        if not Course.is_valid_units(units):
            raise ValueError("Units must be between 1 and 4.")

        self.code = code
        self.name = name
        self.units = units

        Course.total_courses += 1

    # Static Method
    @staticmethod
    def is_valid_units(units: int):
        return isinstance(units, int) and 1 <= units <= 4

    # Dunder Methods
    def __str__(self):
        return f"{self.name} ({self.code}) - {self.units} Units"

    def __repr__(self):
        return f"Course(code={self.code!r}, name={self.name!r}, units={self.units})"

    def __eq__(self, other):
        if not isinstance(other, Course):
            return NotImplemented
        return self.code == other.code

    def __hash__(self):
        return hash(self.code)


class Student(Person):

    # Class Variable
    total_students = 0

    def __init__(self,
                 name: str,
                 national_id: str,
                 age: int,
                 student_id: str,
                 major: str = "Unknown"):

        super().__init__(name, national_id, age)

        if not Student.validate_student_id(student_id):
            raise ValueError("Invalid student ID.")

        self.student_id = student_id
        self.major = major
        self.courses = {}

        Student.total_students += 1

    # Course Methods
    def add_course(self, course: Course):
        if course.code in self.courses:
            raise ValueError("Course already exists.")

        self.courses[course.code] = (course, None)

    def set_grade(self, course_code: str, grade: float):
        if course_code not in self.courses:
            raise ValueError("Course not found.")

        if not (0 <= grade <= 20):
            raise ValueError("Grade must be between 0 and 20.")

        course, _ = self.courses[course_code]
        self.courses[course_code] = (course, grade)

    # Properties
    @property
    def gpa(self):
        total_units = 0
        weighted_sum = 0

        for course, grade in self.courses.values():
            if grade is not None:
                total_units += course.units
                weighted_sum += grade * course.units

        if total_units == 0:
            return 0

        return round(weighted_sum / total_units, 2)

    @property
    def passed_units(self):
        return sum(
            course.units
            for course, grade in self.courses.values()
            if grade is not None and grade >= 10
        )

    # Static Method
    @staticmethod
    def validate_student_id(student_id: str):
        return student_id.isdigit() and len(student_id) == 9

    # Override
    def show_info(self):
        return (
            f"{super().show_info()} | "
            f"Student ID: {self.student_id} | "
            f"Major: {self.major} | "
            f"GPA: {self.gpa}"
        )

    # Transcript
    def show_transcript(self):
        lines = [f"----- Transcript of {self.name} -----"]

        if not self.courses:
            lines.append("No courses.")

        for course, grade in self.courses.values():
            grade_text = "Not Set" if grade is None else grade
            lines.append(f"{course.name} ({course.units} Units): {grade_text}")

        lines.append(f"GPA: {self.gpa}")
        lines.append(f"Passed Units: {self.passed_units}")

        return "\n".join(lines)

    # Dunder Methods
    def __str__(self):
        return self.show_info()

    def __repr__(self):
        return (
            f"Student(student_id={self.student_id!r}, "
            f"name={self.name!r}, "
            f"gpa={self.gpa})"
        )

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.student_id == other.student_id

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.gpa < other.gpa

    def __hash__(self):
        return hash(self.student_id)


# Test
course1 = Course("CS101", "Programming", 3)
course2 = Course("MA101", "Mathematics", 4)

student = Student(
    "Sara",
    "1234567890",
    19,
    "401234567",
    "Computer Science"
)

student.add_course(course1)
student.add_course(course2)

student.set_grade("CS101", 18)
student.set_grade("MA101", 16)

print(student)
print()
print(student.show_transcript())



# ==========================
# sorting_algorithms.py
# ==========================

# Merge Sort
def merge_sort(items, key=lambda x: x, reverse=False):

    if len(items) <= 1:
        return items[:]

    mid = len(items) // 2

    left = merge_sort(items[:mid], key, reverse)
    right = merge_sort(items[mid:], key, reverse)

    return _merge(left, right, key, reverse)


def _merge(left, right, key, reverse):

    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if reverse:
            take_left = key(left[i]) >= key(right[j])
        else:
            take_left = key(left[i]) <= key(right[j])

        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Bubble Sort
def bubble_sort(items, key=lambda x: x, reverse=False):

    arr = items[:]

    n = len(arr)

    for i in range(n - 1):

        swapped = False

        for j in range(n - 1 - i):

            if reverse:
                should_swap = key(arr[j]) < key(arr[j + 1])
            else:
                should_swap = key(arr[j]) > key(arr[j + 1])

            if should_swap:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# ==========================
# data_analysis.py
# ==========================

import numpy as np


def analyze_grades(grades: list):

    if not grades:
        return {
            "Average": 0.0,
            "Max": None,
            "Min": None,
            "Std": 0.0,
            "Passed": 0,
            "Failed": 0,
        }

    arr = np.array(grades, dtype=float)

    return {
        "Average": round(float(np.mean(arr)), 2),
        "Max": float(np.max(arr)),
        "Min": float(np.min(arr)),
        "Std": round(float(np.std(arr)), 2),
        "Passed": int(np.sum(arr >= 10)),
        "Failed": int(np.sum(arr < 10)),
    }


# Report
def print_analysis_report(grades):

    stats = analyze_grades(grades)

    print("----- Class Statistics -----")

    for key, value in stats.items():
        print(f"{key}: {value}")


        # ==========================
# management_system.py
# ==========================

from student import Student
from course import Course
from sorting_algorithms import merge_sort, bubble_sort
from data_analysis import analyze_grades, print_analysis_report


class SchoolManagementSystem:

    def __init__(self, name="School Management System"):
        self.name = name
        self.students = {}
        self.courses = {}

    # Student Management
    def add_student(self, student: Student):

        if not Student.validate_student_id(student.student_id):
            raise ValueError("Invalid student ID.")

        if student.student_id in self.students:
            raise ValueError("Student already exists.")

        self.students[student.student_id] = student

    def remove_student(self, student_id):

        if student_id not in self.students:
            raise ValueError("Student not found.")

        self.students.pop(student_id)

    # Course Management
    def add_course(self, course: Course):

        if not Course.is_valid_units(course.units):
            raise ValueError("Invalid units.")

        if course.code in self.courses:
            raise ValueError("Course already exists.")

        self.courses[course.code] = course

    def enroll_student_in_course(self, student_id, course_code):

        student = self._get_student(student_id)
        course = self._get_course(course_code)

        student.add_course(course)

    def register_grade(self, student_id, course_code, grade):

        student = self._get_student(student_id)
        student.set_grade(course_code, grade)

    # Display
    def show_student_transcript(self, student_id):

        student = self._get_student(student_id)
        print(student.show_transcript())

    def list_students(self):

        for student in self.students.values():
            print(student.show_info())

    # Sorting
    def sort_students_by_gpa(self, descending=True, algorithm="merge"):

        return self._sort(
            list(self.students.values()),
            key=lambda s: s.gpa,
            reverse=descending,
            algorithm=algorithm
        )

    def sort_students_by_units(self, descending=True, algorithm="merge"):

        return self._sort(
            list(self.students.values()),
            key=lambda s: s.passed_units,
            reverse=descending,
            algorithm=algorithm
        )

    def sort_students_by_name(self, algorithm="merge"):

        return self._sort(
            list(self.students.values()),
            key=lambda s: s.name,
            reverse=False,
            algorithm=algorithm
        )

    @staticmethod
    def _sort(items, key, reverse, algorithm):

        if algorithm == "merge":
            return merge_sort(items, key=key, reverse=reverse)

        elif algorithm == "bubble":
            return bubble_sort(items, key=key, reverse=reverse)

        raise ValueError("Algorithm must be merge or bubble.")

    # Statistics
    def get_all_grades(self, course_code=None):

        grades = []

        for student in self.students.values():

            for course, grade in student.courses.values():

                if grade is None:
                    continue

                if course_code is None or course.code == course_code:
                    grades.append(grade)

        return grades

    def class_statistics(self, course_code=None):

        grades = self.get_all_grades(course_code)

        return analyze_grades(grades)

    def print_class_statistics(self, course_code=None):

        grades = self.get_all_grades(course_code)

        print_analysis_report(grades)

    # Helper Methods
    def _get_student(self, student_id):

        if student_id not in self.students:
            raise ValueError("Student not found.")

        return self.students[student_id]

    def _get_course(self, course_code):

        if course_code not in self.courses:
            raise ValueError("Course not found.")

        return self.courses[course_code]

    # Dunder Methods
    def __str__(self):

        return (
            f"{self.name} | "
            f"Students: {len(self.students)} | "
            f"Courses: {len(self.courses)}"
        )

    def __len__(self):

        return len(self.students)


# ==========================
# main.py
# ==========================

from student import Student
from course import Course
from management_system import SchoolManagementSystem


def main():

    system = SchoolManagementSystem("Computer Science Faculty")

    courses = [
        Course("CE101", "Advanced Programming", 3),
        Course("CE102", "Data Structures", 4),
        Course("CE103", "Discrete Mathematics", 3),
        Course("CE104", "Probability", 3),
    ]

    for course in courses:
        system.add_course(course)

    students = [

        ("Ali", "0011223344", 20, "401123456", "Computer Engineering"),

        ("Sara", "0011223355", 21, "401123457", "Computer Engineering"),

        ("Reza", "0011223366", 22, "401123458", "Electrical Engineering"),

        ("Maryam", "0011223377", 20, "401123459", "Computer Engineering"),
    ]

    for data in students:
        system.add_student(Student(*data))

    grades = {

        "401123456": {
            "CE101": 18.5,
            "CE102": 16,
            "CE103": 19
        },

        "401123457": {
            "CE101": 20,
            "CE102": 19.5,
            "CE104": 17
        },

        "401123458": {
            "CE101": 9.5,
            "CE102": 11,
            "CE103": 8
        },

        "401123459": {
            "CE101": 14,
            "CE102": 15.5,
            "CE104": 13
        }
    }

    for sid, student_grades in grades.items():

        for course_code, grade in student_grades.items():

            system.enroll_student_in_course(sid, course_code)
            system.register_grade(sid, course_code, grade)

    system.list_students()

    print()

    system.show_student_transcript("401123456")

    print()

    for student in system.sort_students_by_gpa():

        print(student.name, student.gpa)

    print()

    system.print_class_statistics()

    print()

    system.remove_student("401123458")

    print(system)

    print(Student.total_students)
    print(Course.total_courses)


if __name__ == "__main__":
    main()