# models/manager.py

from __future__ import annotations
import os
import shutil
from datetime import datetime

from models.student import Student
from models.subject import Subject
from models.record import Record


class SystemManager:
    """
    Main controller that handles all SMS operations with improved error handling,
    data validation, and additional features.
    """

    def __init__(self, data_folder="data"):
        self.data_folder = data_folder

        # Memory dictionaries
        self.students = {}       # student_id -> Student
        self.subjects = {}       # subject_code -> Subject
        self.records = {}        # (student_id, subject_code) -> Record

        # Ensure data folder exists
        if not os.path.exists(self.data_folder):
            os.makedirs(self.data_folder)

        # File paths
        self.students_file = os.path.join(data_folder, "students.txt")
        self.subjects_file = os.path.join(data_folder, "subjects.txt")
        self.records_file = os.path.join(data_folder, "records.txt")

        # Load data at start
        self.load_all_data()

    # -----------------------------------------------------------
    # File Loading with Error Handling
    # -----------------------------------------------------------
    def load_all_data(self):
        """Load all data from files with proper error handling."""
        try:
            self._load_students()
            self._load_subjects()
            self._load_records()
        except Exception as e:
            print(f"Error loading data: {e}")
            raise

    def _load_students(self):
        """Load students from file."""
        if not os.path.exists(self.students_file):
            open(self.students_file, "w").close()
            return

        try:
            with open(self.students_file, "r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if line:
                        try:
                            student = Student.from_line(line)
                            self.students[student.student_id] = student
                        except Exception as e:
                            print(f"Warning: Skipping invalid student at line {line_num}: {e}")
        except Exception as e:
            raise IOError(f"Failed to load students file: {e}")

    def _load_subjects(self):
        """Load subjects from file."""
        if not os.path.exists(self.subjects_file):
            open(self.subjects_file, "w").close()
            return

        try:
            with open(self.subjects_file, "r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if line:
                        try:
                            subject = Subject.from_line(line)
                            self.subjects[subject.subject_code] = subject
                        except Exception as e:
                            print(f"Warning: Skipping invalid subject at line {line_num}: {e}")
        except Exception as e:
            raise IOError(f"Failed to load subjects file: {e}")

    def _load_records(self):
        """Load records from file."""
        if not os.path.exists(self.records_file):
            open(self.records_file, "w").close()
            return

        try:
            with open(self.records_file, "r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if line:
                        try:
                            rec = Record.from_line(line)
                            self.records[(rec.student_id, rec.subject_code)] = rec
                        except Exception as e:
                            print(f"Warning: Skipping invalid record at line {line_num}: {e}")
        except Exception as e:
            raise IOError(f"Failed to load records file: {e}")

    # -----------------------------------------------------------
    # Save Functions with Backup
    # -----------------------------------------------------------
    def create_backup(self):
        """Create backup of all data files."""
        backup_folder = os.path.join(self.data_folder, "backups")
        if not os.path.exists(backup_folder):
            os.makedirs(backup_folder)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_subfolder = os.path.join(backup_folder, f"backup_{timestamp}")
        os.makedirs(backup_subfolder)
        
        for filename in [self.students_file, self.subjects_file, self.records_file]:
            if os.path.exists(filename):
                shutil.copy(filename, backup_subfolder)
        
        return backup_subfolder

    def save_all_data(self):
        """Save all data with error handling."""
        try:
            self._save_students()
            self._save_subjects()
            self._save_records()
        except Exception as e:
            print(f"Error saving data: {e}")
            raise

    def _save_students(self):
        """Save students to file."""
        try:
            with open(self.students_file, "w", encoding="utf-8") as f:
                for s in sorted(self.students.values(), key=lambda x: x.student_id):
                    f.write(s.to_line() + "\n")
        except Exception as e:
            raise IOError(f"Failed to save students: {e}")

    def _save_subjects(self):
        """Save subjects to file."""
        try:
            with open(self.subjects_file, "w", encoding="utf-8") as f:
                for s in sorted(self.subjects.values(), key=lambda x: x.subject_code):
                    f.write(s.to_line() + "\n")
        except Exception as e:
            raise IOError(f"Failed to save subjects: {e}")

    def _save_records(self):
        """Save records to file."""
        try:
            with open(self.records_file, "w", encoding="utf-8") as f:
                for r in sorted(self.records.values(), key=lambda x: (x.student_id, x.subject_code)):
                    f.write(r.to_line() + "\n")
        except Exception as e:
            raise IOError(f"Failed to save records: {e}")

    # -----------------------------------------------------------
    # Student Management
    # -----------------------------------------------------------
    def add_student(self, student_id: str, name: str, section: str):
        """Add a new student."""
        if student_id in self.students:
            raise ValueError(f"Student ID '{student_id}' already exists.")
        self.students[student_id] = Student(student_id, name, section)
        self._save_students()

    def update_student(self, student_id: str, name: str = None, section: str = None):
        """Update student information."""
        if student_id not in self.students:
            raise ValueError(f"Student '{student_id}' does not exist.")
        
        self.students[student_id].update_info(name, section)
        self._save_students()

    def delete_student(self, student_id: str):
        """Delete a student and all their records."""
        if student_id not in self.students:
            raise ValueError(f"Student '{student_id}' does not exist.")
        
        # Remove student
        del self.students[student_id]
        
        # Remove all records for this student
        keys_to_remove = [key for key in self.records if key[0] == student_id]
        for key in keys_to_remove:
            del self.records[key]
        
        self._save_students()
        self._save_records()

    def search_students(self, query: str) -> list[Student]:
        """Search students by name or ID."""
        query = query.lower().strip()
        results = []
        for student in self.students.values():
            if (query in student.student_id.lower() or 
                query in student.name.lower() or 
                query in student.section.lower()):
                results.append(student)
        return results

    # -----------------------------------------------------------
    # Subject Management
    # -----------------------------------------------------------
    def add_subject(self, code: str, name: str, ch: int):
        """Add a new subject."""
        code = code.strip().upper()
        if code in self.subjects:
            raise ValueError(f"Subject code '{code}' already exists.")
        self.subjects[code] = Subject(code, name, ch)
        self._save_subjects()

    def update_subject(self, code: str, name: str = None, ch: int = None):
        """Update subject information."""
        code = code.strip().upper()
        if code not in self.subjects:
            raise ValueError(f"Subject '{code}' does not exist.")
        
        self.subjects[code].update_info(name, ch)
        self._save_subjects()

    def delete_subject(self, code: str):
        """Delete a subject and all associated records."""
        code = code.strip().upper()
        if code not in self.subjects:
            raise ValueError(f"Subject '{code}' does not exist.")
        
        # Remove subject
        del self.subjects[code]
        
        # Remove all records for this subject
        keys_to_remove = [key for key in self.records if key[1] == code]
        for key in keys_to_remove:
            del self.records[key]
        
        self._save_subjects()
        self._save_records()

    # -----------------------------------------------------------
    # Enrollment Management
    # -----------------------------------------------------------
    def enroll_student(self, student_id: str, subject_code: str):
        """Enroll a student in a subject."""
        if student_id not in self.students:
            raise ValueError(f"Student '{student_id}' does not exist.")
        
        subject_code = subject_code.strip().upper()
        if subject_code not in self.subjects:
            raise ValueError(f"Subject '{subject_code}' does not exist.")

        key = (student_id, subject_code)
        if key in self.records:
            raise ValueError(f"Student already enrolled in '{subject_code}'.")

        self.records[key] = Record(student_id, subject_code)
        self._save_records()

    def unenroll_student(self, student_id: str, subject_code: str):
        """Unenroll a student from a subject."""
        subject_code = subject_code.strip().upper()
        key = (student_id, subject_code)
        
        if key not in self.records:
            raise ValueError(f"Student not enrolled in '{subject_code}'.")
        
        del self.records[key]
        self._save_records()

    # -----------------------------------------------------------
    # Grade Management
    # -----------------------------------------------------------
    def add_grade(self, student_id: str, subject_code: str, grade: int):
        """Add a grade to a student's record."""
        subject_code = subject_code.strip().upper()
        key = (student_id, subject_code)
        
        if key not in self.records:
            raise ValueError("Record does not exist. Enroll student first.")

        self.records[key].add_grade(grade)
        self._save_records()

    def update_grade(self, student_id: str, subject_code: str, index: int, new_grade: int):
        """Update an existing grade."""
        subject_code = subject_code.strip().upper()
        key = (student_id, subject_code)
        
        if key not in self.records:
            raise ValueError("Record does not exist.")
        
        self.records[key].update_grade(index, new_grade)
        self._save_records()

    # -----------------------------------------------------------
    # Attendance Management
    # -----------------------------------------------------------
    def mark_attendance(self, student_id: str, subject_code: str, present: bool):
        """Mark attendance for a student."""
        subject_code = subject_code.strip().upper()
        key = (student_id, subject_code)
        
        if key not in self.records:
            raise ValueError("Record does not exist.")

        if present:
            self.records[key].mark_present()
        else:
            self.records[key].mark_absent()

        self._save_records()

    def bulk_mark_attendance(self, subject_code: str, present_ids: list[str]):
        """Mark attendance for multiple students in a subject."""
        subject_code = subject_code.strip().upper()
        
        if subject_code not in self.subjects:
            raise ValueError(f"Subject '{subject_code}' does not exist.")
        
        # Get all enrolled students
        enrolled = [key for key in self.records if key[1] == subject_code]
        
        for student_id, _ in enrolled:
            self.mark_attendance(student_id, subject_code, student_id in present_ids)

    # -----------------------------------------------------------
    # Reporting
    # -----------------------------------------------------------
    def get_student_report(self, student_id: str) -> str:
        """Generate detailed report for a student."""
        if student_id not in self.students:
            raise ValueError("Student not found.")

        student = self.students[student_id]
        student_records = [
            r for (sid, _), r in self.records.items() if sid == student_id
        ]

        report = []
        report.append("=" * 60)
        report.append(f"STUDENT REPORT: {student.name} ({student.student_id})")
        report.append("=" * 60)
        report.append(f"Section: {student.section}")
        report.append(f"Subjects Enrolled: {len(student_records)}")
        report.append("")

        if not student_records:
            report.append("No subjects enrolled.")
            return "\n".join(report)

        total_credits = 0
        weighted_sum = 0

        for rec in student_records:
            sub = self.subjects.get(rec.subject_code)
            avg = rec.average_grade()
            att_pct = rec.attendance_percentage()
            
            report.append(f"Subject: {sub.subject_name} ({sub.subject_code})")
            report.append(f"  Credit Hours: {sub.credit_hours}")
            report.append(f"  Grades: {rec.grades}")
            report.append(f"  Average: {avg:.2f} (Letter: {rec.letter_grade()})")
            report.append(f"  Attendance: {rec.attended}/{rec.total_classes} ({att_pct:.1f}%)")
            report.append(f"  Status: {'✓ Good' if rec.is_attendance_good() else '✗ Low'}")
            report.append("")
            
            # Calculate GPA
            total_credits += sub.credit_hours
            weighted_sum += avg * sub.credit_hours

        # Overall GPA
        if total_credits > 0:
            gpa = (weighted_sum / total_credits) / 25  # Convert to 4.0 scale
            report.append(f"Overall GPA: {gpa:.2f} / 4.0")
        
        report.append("=" * 60)
        return "\n".join(report)

    def get_subject_report(self, subject_code: str) -> str:
        """Generate report for a subject showing all enrolled students."""
        subject_code = subject_code.strip().upper()
        
        if subject_code not in self.subjects:
            raise ValueError(f"Subject '{subject_code}' not found.")

        subject = self.subjects[subject_code]
        enrolled = [(sid, r) for (sid, sc), r in self.records.items() if sc == subject_code]

        report = []
        report.append("=" * 60)
        report.append(f"SUBJECT REPORT: {subject.subject_name} ({subject.subject_code})")
        report.append("=" * 60)
        report.append(f"Credit Hours: {subject.credit_hours}")
        report.append(f"Total Enrolled: {len(enrolled)}")
        report.append("")

        if not enrolled:
            report.append("No students enrolled.")
            return "\n".join(report)

        report.append(f"{'Student ID':<12} {'Name':<25} {'Avg Grade':<12} {'Attendance':<15}")
        report.append("-" * 60)

        for student_id, rec in sorted(enrolled, key=lambda x: x[0]):
            student = self.students[student_id]
            avg = rec.average_grade()
            att_pct = rec.attendance_percentage()
            report.append(
                f"{student_id:<12} {student.name:<25} {avg:>6.2f} ({rec.letter_grade()})  "
                f"{rec.attended}/{rec.total_classes} ({att_pct:.1f}%)"
            )

        report.append("=" * 60)
        return "\n".join(report)

    def list_all_students(self) -> str:
        """List all students with enrollment count."""
        if not self.students:
            return "No students available."

        lines = []
        for student in sorted(self.students.values(), key=lambda x: x.student_id):
            # Count enrolled subjects
            count = sum(1 for key in self.records if key[0] == student.student_id)
            lines.append(f"{student} - Enrolled in {count} subject(s)")
        
        return "\n".join(lines)

    def list_all_subjects(self) -> str:
        """List all subjects with enrollment count."""
        if not self.subjects:
            return "No subjects available."

        lines = []
        for subject in sorted(self.subjects.values(), key=lambda x: x.subject_code):
            # Count enrolled students
            count = sum(1 for key in self.records if key[1] == subject.subject_code)
            lines.append(f"{subject} - {count} student(s) enrolled")
        
        return "\n".join(lines)

    def get_top_students(self, limit: int = 10) -> list[tuple[Student, float]]:
        """Get top performing students by GPA."""
        student_gpas = []
        
        for student_id, student in self.students.items():
            student_records = [r for (sid, _), r in self.records.items() if sid == student_id]
            
            if not student_records:
                continue
            
            total_credits = 0
            weighted_sum = 0
            
            for rec in student_records:
                sub = self.subjects[rec.subject_code]
                avg = rec.average_grade()
                total_credits += sub.credit_hours
                weighted_sum += avg * sub.credit_hours
            
            if total_credits > 0:
                gpa = (weighted_sum / total_credits) / 25
                student_gpas.append((student, gpa))
        
        student_gpas.sort(key=lambda x: x[1], reverse=True)
        return student_gpas[:limit]