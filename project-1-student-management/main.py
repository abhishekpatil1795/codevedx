"""Console-based student management system for the CodeVedX internship."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


DATA_FILE = Path(__file__).with_name("students.json")


@dataclass
class Student:
    student_id: str
    name: str
    course: str
    marks: float


class StudentManager:
    """Manage student records and persist them to a JSON file."""

    def __init__(self, data_file: Path = DATA_FILE) -> None:
        self.data_file = Path(data_file)
        self.students: list[Student] = []
        self.load()

    def load(self) -> None:
        if not self.data_file.exists():
            self.students = []
            return
        try:
            raw_records = json.loads(self.data_file.read_text(encoding="utf-8"))
            self.students = [Student(**record) for record in raw_records]
        except (json.JSONDecodeError, OSError, TypeError, ValueError):
            print("Warning: saved data could not be read. Starting with no records.")
            self.students = []

    def save(self) -> None:
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        payload = [asdict(student) for student in self.students]
        self.data_file.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def add(self, student: Student) -> None:
        if self.find(student.student_id):
            raise ValueError("A student with that ID already exists.")
        self.students.append(student)
        self.save()

    def find(self, student_id: str) -> Student | None:
        return next((s for s in self.students if s.student_id == student_id), None)

    def search(self, query: str) -> list[Student]:
        query = query.casefold()
        return [s for s in self.students if query in s.student_id.casefold() or query in s.name.casefold()]

    def update(self, student_id: str, name: str, course: str, marks: float) -> None:
        student = self.find(student_id)
        if student is None:
            raise ValueError("Student not found.")
        student.name, student.course, student.marks = name, course, marks
        self.save()

    def delete(self, student_id: str) -> None:
        student = self.find(student_id)
        if student is None:
            raise ValueError("Student not found.")
        self.students.remove(student)
        self.save()


def read_non_empty(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_marks(prompt: str = "Marks (0-100): ") -> float:
    while True:
        try:
            marks = float(input(prompt).strip())
            if 0 <= marks <= 100:
                return marks
        except ValueError:
            pass
        print("Enter a number between 0 and 100.")


def print_students(students: Iterable[Student]) -> None:
    records = list(students)
    if not records:
        print("No student records found.")
        return
    print("\nID       Name                 Course               Marks")
    print("-" * 58)
    for student in records:
        print(f"{student.student_id:<8} {student.name:<20} {student.course:<20} {student.marks:>5.1f}")


def add_student(manager: StudentManager) -> None:
    student = Student(
        read_non_empty("Student ID: "),
        read_non_empty("Name: "),
        read_non_empty("Course: "),
        read_marks(),
    )
    try:
        manager.add(student)
        print("Student added successfully.")
    except ValueError as error:
        print(error)


def update_student(manager: StudentManager) -> None:
    student_id = read_non_empty("Student ID to update: ")
    if manager.find(student_id) is None:
        print("Student not found.")
        return
    try:
        manager.update(student_id, read_non_empty("New name: "), read_non_empty("New course: "), read_marks())
        print("Student updated successfully.")
    except ValueError as error:
        print(error)


def run() -> None:
    manager = StudentManager()
    actions = {
        "1": lambda: add_student(manager),
        "2": lambda: print_students(manager.students),
        "3": lambda: print_students(manager.search(read_non_empty("Search by ID or name: "))),
        "4": lambda: update_student(manager),
        "5": lambda: delete_student(manager),
    }
    while True:
        print("\n=== Student Management System ===")
        print("1. Add student\n2. View all students\n3. Search\n4. Update\n5. Delete\n6. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "6":
            print("Goodbye!")
            return
        action = actions.get(choice)
        if action:
            action()
        else:
            print("Choose an option from 1 to 6.")


def delete_student(manager: StudentManager) -> None:
    student_id = read_non_empty("Student ID to delete: ")
    try:
        manager.delete(student_id)
        print("Student deleted successfully.")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    run()

