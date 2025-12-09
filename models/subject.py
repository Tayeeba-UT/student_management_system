# models/subject.py

from __future__ import annotations


class Subject:
    """
    Represents a subject in the SMS.

    Attributes:
        subject_code (str): Unique identifier like "CS101"
        subject_name (str): e.g. "Programming Fundamentals"
        credit_hours (int): e.g. 3 or 4
    """

    def __init__(self, subject_code: str, subject_name: str, credit_hours: int) -> None:
        self.subject_code = subject_code.strip()
        self.subject_name = subject_name.strip()
        self.credit_hours = int(credit_hours)

    def to_line(self) -> str:
        """
        Convert this subject to a line for subjects.txt.

        Format:
            subject_code | subject_name | credit_hours
        """
        return f"{self.subject_code} | {self.subject_name} | {self.credit_hours}"

    @classmethod
    def from_line(cls, line: str) -> Subject:
        """
        Create a Subject object from a line in subjects.txt.
        """
        parts = [p.strip() for p in line.strip().split("|")]
        if len(parts) != 3:
            raise ValueError(f"Invalid subject line: {line}")

        code, name, ch = parts
        return cls(code, name, int(ch))

    def __str__(self) -> str:
        return f"[{self.subject_code}] {self.subject_name} ({self.credit_hours} CH)"

    def __repr__(self):
        return (
            f"Subject(subject_code={self.subject_code!r}, "
            f"subject_name={self.subject_name!r}, "
            f"credit_hours={self.credit_hours!r})"
        )
