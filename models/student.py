# models/student.py

from __future__ import annotations


class Student:
    """
    Represents a single student in the system.

    Attributes:
        student_id (str): Unique ID for the student (e.g. "1001").
        name (str): Full name of the student.
        section (str): Section / batch (e.g. "BSCS-3A").
    """

    def __init__(self, student_id: str, name: str, section: str) -> None:
        # Validation
        if not student_id or not student_id.strip():
            raise ValueError("Student ID cannot be empty")
        if not name or not name.strip():
            raise ValueError("Student name cannot be empty")
        if not section or not section.strip():
            raise ValueError("Section cannot be empty")
        
        self.student_id = student_id.strip()
        self.name = name.strip()
        self.section = section.strip()

    def update_info(self, name: str = None, section: str = None) -> None:
        """
        Update student information.
        
        Args:
            name: New name (optional)
            section: New section (optional)
        """
        if name is not None:
            if not name.strip():
                raise ValueError("Name cannot be empty")
            self.name = name.strip()
        
        if section is not None:
            if not section.strip():
                raise ValueError("Section cannot be empty")
            self.section = section.strip()

    def to_line(self) -> str:
        """
        Convert this student to a single line of text
        for storage in students.txt.

        Format:
            student_id | name | section

        Example:
            1001 | Alice Johnson | BSCS-3A
        """
        return f"{self.student_id} | {self.name} | {self.section}"

    @classmethod
    def from_line(cls, line: str) -> Student:
        """
        Create a Student object from a line in students.txt.

        Expects format:
            student_id | name | section
        """
        if not line or not line.strip():
            raise ValueError("Cannot create student from empty line")
        
        parts = [part.strip() for part in line.strip().split("|")]
        if len(parts) != 3:
            raise ValueError(f"Invalid student line format: {line!r}")

        student_id, name, section = parts
        return cls(student_id=student_id, name=name, section=section)

    def __str__(self) -> str:
        """
        Human-readable string for printing in reports and menus.
        """
        return f"[{self.student_id}] {self.name} ({self.section})"

    def __repr__(self) -> str:
        return (
            f"Student(student_id={self.student_id!r}, "
            f"name={self.name!r}, section={self.section!r})"
        )

    def __eq__(self, other) -> bool:
        """Check equality based on student_id"""
        if not isinstance(other, Student):
            return False
        return self.student_id == other.student_id

    def __hash__(self) -> int:
        """Make Student hashable based on student_id"""
        return hash(self.student_id)