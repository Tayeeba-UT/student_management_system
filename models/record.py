# models/record.py

from __future__ import annotations
import json


class Record:
    """
    Represents grade + attendance record for a student in a specific subject.

    Attributes:
        student_id (str)
        subject_code (str)
        grades (list[int])
        attended (int)
        total_classes (int)
    """

    MIN_GRADE = 0
    MAX_GRADE = 100

    def __init__(self, student_id: str, subject_code: str, grades=None,
                 attended: int = 0, total_classes: int = 0):

        if not student_id or not student_id.strip():
            raise ValueError("Student ID cannot be empty")
        if not subject_code or not subject_code.strip():
            raise ValueError("Subject code cannot be empty")
        
        self.student_id = student_id.strip()
        self.subject_code = subject_code.strip()

        self.grades = grades if grades is not None else []
        self.attended = int(attended)
        self.total_classes = int(total_classes)
        
        # Validate initial data
        if self.attended < 0 or self.total_classes < 0:
            raise ValueError("Attendance values cannot be negative")
        if self.attended > self.total_classes:
            raise ValueError("Attended classes cannot exceed total classes")

    # -----------------------
    # Grade Handling
    # -----------------------
    @staticmethod
    def letter_to_numeric(letter_grade: str) -> int:
        """Convert letter grade to numeric grade."""
        letter_grade = letter_grade.strip().upper()
        conversion = {
            'A+': 97, 'A': 95, 'A-': 92,
            'B+': 87, 'B': 85, 'B-': 82,
            'C+': 77, 'C': 75, 'C-': 72,
            'D+': 67, 'D': 65, 'D-': 62,
            'F': 50
        }
        if letter_grade in conversion:
            return conversion[letter_grade]
        raise ValueError(
            f"Invalid letter grade '{letter_grade}'. "
            f"Valid grades: A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F"
        )

    def add_grade(self, grade):
        """
        Add a grade with validation.
        Accepts both numeric (0-100) and letter grades (A, B+, etc.)
        """
        # Try to convert to int first
        try:
            grade_value = int(grade)
        except (ValueError, TypeError):
            # If it fails, try letter grade conversion
            try:
                grade_value = self.letter_to_numeric(str(grade))
            except ValueError:
                raise ValueError(
                    f"Invalid grade '{grade}'. Enter a number (0-100) or "
                    f"letter grade (A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F)"
                )
        
        # Validate range
        if grade_value < self.MIN_GRADE or grade_value > self.MAX_GRADE:
            raise ValueError(
                f"Grade must be between {self.MIN_GRADE} and {self.MAX_GRADE}"
            )
        
        self.grades.append(grade_value)

    def update_grade(self, index: int, new_grade):
        """
        Update an existing grade at the given index.
        Accepts both numeric (0-100) and letter grades.
        """
        if index < 0 or index >= len(self.grades):
            raise ValueError(f"Invalid grade index: {index}")
        
        # Try to convert to int first
        try:
            grade_value = int(new_grade)
        except (ValueError, TypeError):
            # If it fails, try letter grade conversion
            try:
                grade_value = self.letter_to_numeric(str(new_grade))
            except ValueError:
                raise ValueError(
                    f"Invalid grade '{new_grade}'. Enter a number (0-100) or "
                    f"letter grade (A+, A, A-, B+, B, B-, C+, C, C-, D+, D, D-, F)"
                )
        
        # Validate range
        if grade_value < self.MIN_GRADE or grade_value > self.MAX_GRADE:
            raise ValueError(
                f"Grade must be between {self.MIN_GRADE} and {self.MAX_GRADE}"
            )
        
        self.grades[index] = grade_value

    def remove_grade(self, index: int):
        """Remove a grade at the given index."""
        if index < 0 or index >= len(self.grades):
            raise ValueError(f"Invalid grade index: {index}")
        del self.grades[index]

    def average_grade(self) -> float:
        """Calculate average grade."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def letter_grade(self) -> str:
        """Convert average grade to letter grade."""
        avg = self.average_grade()
        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    # -----------------------
    # Attendance Handling
    # -----------------------
    def mark_present(self):
        """Mark student as present."""
        self.attended += 1
        self.total_classes += 1

    def mark_absent(self):
        """Mark student as absent."""
        self.total_classes += 1

    def update_attendance(self, attended: int, total_classes: int):
        """Manually update attendance records."""
        attended = int(attended)
        total_classes = int(total_classes)
        
        if attended < 0 or total_classes < 0:
            raise ValueError("Attendance values cannot be negative")
        if attended > total_classes:
            raise ValueError("Attended classes cannot exceed total classes")
        
        self.attended = attended
        self.total_classes = total_classes

    def attendance_percentage(self) -> float:
        """Calculate attendance percentage."""
        if self.total_classes == 0:
            return 0.0
        return (self.attended / self.total_classes) * 100

    def is_attendance_good(self, threshold: float = 75.0) -> bool:
        """Check if attendance meets minimum threshold."""
        return self.attendance_percentage() >= threshold

    # -----------------------
    # Storage (Text File)
    # -----------------------
    def to_line(self) -> str:
        """
        Format:
        student_id | subject_code | grades=[85,90] | attendance=12/15
        """
        grades_json = json.dumps(self.grades)
        return (
            f"{self.student_id} | {self.subject_code} | "
            f"grades={grades_json} | attendance={self.attended}/{self.total_classes}"
        )

    @classmethod
    def from_line(cls, line: str) -> "Record":
        """
        Parses a line stored in records.txt.
        Uses json.loads instead of eval for security.
        """
        try:
            if not line or not line.strip():
                raise ValueError("Cannot create record from empty line")
            
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != 4:
                raise ValueError(f"Expected 4 parts, got {len(parts)}")
            
            student_id = parts[0]
            subject_code = parts[1]

            # Parse grades safely using json
            grades_part = parts[2].split("=", 1)[1].strip()
            grades_list = json.loads(grades_part)
            
            if not isinstance(grades_list, list):
                raise ValueError("Grades must be a list")

            # Parse attendance
            attendance_part = parts[3].split("=", 1)[1]
            attended, total = attendance_part.split("/")
            attended = int(attended)
            total = int(total)

            return cls(student_id, subject_code, grades_list, attended, total)

        except Exception as e:
            raise ValueError(f"Invalid record line format: {line}") from e

    def __str__(self) -> str:
        return (
            f"Record(student={self.student_id}, subject={self.subject_code}, "
            f"grades={self.grades}, attendance={self.attended}/{self.total_classes})"
        )

    def __repr__(self) -> str:
        return self.__str__()