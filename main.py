# main.py

from models.manager import SystemManager

def print_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Add Subject")
    print("3. Enroll Student")
    print("4. Add Grade")
    print("5. Mark Attendance")
    print("6. View Student Report")
    print("7. View All Students")
    print("8. Exit")
    print("=====================================")


def main():
    sm = SystemManager()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                sid = input("Enter Student ID: ")
                name = input("Enter Name: ")
                section = input("Enter Section/Batch: ")
                sm.add_student(sid, name, section)
                print("Student added successfully.")

            elif choice == "2":
                code = input("Enter Subject Code: ")
                name = input("Enter Subject Name: ")
                ch = int(input("Enter Credit Hours: "))
                sm.add_subject(code, name, ch)
                print("Subject added successfully.")

            elif choice == "3":
                sid = input("Enter Student ID: ")
                code = input("Enter Subject Code: ")
                sm.enroll_student(sid, code)
                print("Student enrolled successfully.")

            elif choice == "4":
                sid = input("Enter Student ID: ")
                code = input("Enter Subject Code: ")
                grade = int(input("Enter Grade: "))
                sm.add_grade(sid, code, grade)
                print("Grade added successfully.")

            elif choice == "5":
                sid = input("Enter Student ID: ")
                code = input("Enter Subject Code: ")
                p = input("Present? (y/n): ").lower()
                present = (p == "y")
                sm.mark_attendance(sid, code, present)
                print("Attendance marked.")

            elif choice == "6":
                sid = input("Enter Student ID: ")
                print("\n" + sm.get_student_report(sid))

            elif choice == "7":
                print("\n--- ALL STUDENTS ---")
                print(sm.list_all_students())

            elif choice == "8":
                print("Exiting program...")
                break

            else:
                print("Invalid option. Try again.")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
