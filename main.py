"""
main.py
CLI-based Student Management System.
Demonstrates full CRUD operations using OOP + SQLite.
"""

from student import StudentManager


def print_menu():
    print("\n" + "="*40)
    print("   Student Management System")
    print("="*40)
    print("  1. Add Student")
    print("  2. View All Students")
    print("  3. Search Student")
    print("  4. Update Student")
    print("  5. Delete Student")
    print("  6. Show Statistics")
    print("  7. Exit")
    print("="*40)


def add_student_flow(manager):
    print("\n--- Add New Student ---")
    name        = input("Name        : ").strip()
    roll_number = input("Roll Number : ").strip()
    department  = input("Department  : ").strip()

    while True:
        try:
            year = int(input("Year (1-4)  : "))
            if 1 <= year <= 4:
                break
            print("Year must be between 1 and 4.")
        except ValueError:
            print("Enter a valid number.")

    while True:
        try:
            gpa = float(input("GPA (0-10)  : "))
            if 0 <= gpa <= 10:
                break
            print("GPA must be between 0 and 10.")
        except ValueError:
            print("Enter a valid number.")

    manager.add_student(name, roll_number, department, year, gpa)


def update_student_flow(manager):
    print("\n--- Update Student ---")
    roll_number = input("Enter Roll Number : ").strip()
    print("Fields: name | department | year | gpa")
    field       = input("Field to update   : ").strip().lower()
    new_value   = input(f"New value for '{field}': ").strip()

    if field in ("year",):
        new_value = int(new_value)
    elif field == "gpa":
        new_value = float(new_value)

    manager.update_student(roll_number, field, new_value)


def demo_mode(manager):
    """Adds sample data for demonstration."""
    print("\n[DEMO] Loading sample student data...\n")
    sample_students = [
        ("Vindhya Meenakshi", "CS2022001", "CSE", 3, 8.4),
        ("Priya Sharma",      "CS2022002", "CSE", 3, 7.8),
        ("Anjali Reddy",      "EC2022001", "ECE", 3, 9.1),
        ("Sai Kumar",         "ME2022001", "MECH",3, 7.2),
        ("Divya Lakshmi",     "CS2022003", "CSE", 3, 8.9),
    ]
    for s in sample_students:
        manager.add_student(*s)
    manager.view_all_students()
    manager.show_stats()


def main():
    manager = StudentManager()
    print("\n" + "="*40)
    print("  Student Management System")
    print("  Powered by Python + SQLite")
    print("="*40)

    demo = input("\nLoad demo data? (yes/no): ").strip().lower()
    if demo == "yes":
        demo_mode(manager)

    while True:
        print_menu()
        choice = input("Enter choice (1-7): ").strip()

        if   choice == "1": add_student_flow(manager)
        elif choice == "2": manager.view_all_students()
        elif choice == "3":
            roll = input("Enter Roll Number: ").strip()
            manager.search_student(roll)
        elif choice == "4": update_student_flow(manager)
        elif choice == "5":
            roll = input("Enter Roll Number to delete: ").strip()
            manager.delete_student(roll)
        elif choice == "6": manager.show_stats()
        elif choice == "7":
            print("Exiting... Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice. Enter 1-7.")


if __name__ == "__main__":
    main()
