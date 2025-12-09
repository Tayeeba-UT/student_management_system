**Student Management System**

A Python-based Student Management System (SMS) implemented using Object-Oriented Programming principles. The system manages students, subjects, enrollments, grades, and attendance, with data stored in simple text files. The project follows a modular design with clear separation of responsibilities across classes.

**1. Project Structure**
student_management_system/
│
├── main.py
│
├── models/
│   ├── __init__.py
│   ├── student.py
│   ├── subject.py
│   ├── record.py
│   └── manager.py
│
└── data/
    ├── students.txt
    ├── subjects.txt
    ├── enrollments.txt
    └── records.txt

**2. How to Run the System**

Ensure Python is installed.

Open the terminal inside the project directory.

Run the program using:

python main.py


(or py main.py depending on environment)

Use the menu-driven interface to add students, subjects, enrollments, grades, attendance, and generate reports.

**3. Features Implemented**
**3.1 Add Students**

Allows creation of students with unique IDs, names, and sections.

Stores student records in students.txt.

**3.2 Add Subjects**

Allows creation of subjects with unique codes and credit hours.

Stores subject data in subjects.txt.

**3.3 Student Enrollment**

Enrolls a student into a subject.

Automatically creates a grade and attendance record for the pair.

Mapped in records.txt.

**3.4 Grade Management**

Add multiple grades per subject per student.

Computes average grade.

Displays grade history.

**3.5 Attendance Tracking**

Mark student as present or absent.

Tracks total classes and attendance percentage.

**3.6 Reporting**

Generates a formatted summary including:

Student details

Subjects enrolled

Grades and averages

Attendance and percentages

Overall performance overview

**3.7 Data Storage**

All system data is stored in plain text files, as required:

No JSON

No CSV

No databases

**4. System Design (Classes Overview)
4.1 Student Class**

Represents a student with:

student_id

name

section

Handles conversion to/from text-based storage.

**4.2 Subject Class**

Represents academic subjects with:

subject_code

subject_name

credit_hours

Supports plain-text serialization.

**4.3 Record Class**

Represents each student–subject pair and stores:

grades list

attended classes count

total classes

average grade calculation

attendance percentage calculation

**4.4 SystemManager Class**

The central controller that manages:

Loading and saving all text files

Adding students and subjects

Enrolling students

Recording grades

Marking attendance

Generating reports

Providing clean CLI-level operations

Encapsulates all system logic to maintain clean separation from main.py.

**5. Text File Formats**
students.txt
1001 | Alice Johnson | BSCS-3A

subjects.txt
CS101 | Programming Fundamentals | 3

records.txt
1001 | CS101 | grades=[85, 90] | attendance=12/14

**6. Notes**

The system creates missing data files automatically.

All logic is modularized and follows OOP best practices.

No global variables are used.

All data persistence is handled by the SystemManager class.
