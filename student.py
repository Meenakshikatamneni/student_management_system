"""
student.py
Student class with full CRUD operations using OOP principles.
"""

from database import Database


class Student:
    def __init__(self, name, roll_number, department, year, gpa):
        self.name        = name
        self.roll_number = roll_number
        self.department  = department
        self.year        = year
        self.gpa         = gpa

    def __str__(self):
        return (f"| {self.name:<20} | {self.roll_number:<12} | "
                f"{self.department:<15} | Year {self.year} | GPA: {self.gpa:.1f} |")


class StudentManager:
    def __init__(self):
        self.db = Database()

    # ── CREATE ────────────────────────────────────────────────
    def add_student(self, name, roll_number, department, year, gpa):
        """Adds a new student record."""
        try:
            with self.db:
                self.db.cursor.execute("""
                    INSERT INTO students (name, roll_number, department, year, gpa)
                    VALUES (?, ?, ?, ?, ?)
                """, (name, roll_number, department, year, gpa))
                self.db.commit()
                print(f"✅ Student '{name}' added successfully!")
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                print(f"❌ Roll number '{roll_number}' already exists!")
            else:
                print(f"❌ Error: {e}")

    # ── READ ALL ──────────────────────────────────────────────
    def view_all_students(self):
        """Displays all student records."""
        with self.db:
            self.db.cursor.execute("SELECT * FROM students ORDER BY name")
            rows = self.db.cursor.fetchall()

        if not rows:
            print("No students found.")
            return

        print("\n" + "="*75)
        print(f"{'ID':<5} {'Name':<20} {'Roll No':<12} {'Department':<15} {'Year':<6} {'GPA'}")
        print("="*75)
        for row in rows:
            print(f"{row[0]:<5} {row[1]:<20} {row[2]:<12} {row[3]:<15} {row[4]:<6} {row[5]:.1f}")
        print("="*75)
        print(f"Total Students: {len(rows)}\n")

    # ── READ ONE ──────────────────────────────────────────────
    def search_student(self, roll_number):
        """Searches for a student by roll number."""
        with self.db:
            self.db.cursor.execute(
                "SELECT * FROM students WHERE roll_number = ?", (roll_number,)
            )
            row = self.db.cursor.fetchone()

        if row:
            print(f"\n✅ Student Found:")
            print(f"   ID         : {row[0]}")
            print(f"   Name       : {row[1]}")
            print(f"   Roll No    : {row[2]}")
            print(f"   Department : {row[3]}")
            print(f"   Year       : {row[4]}")
            print(f"   GPA        : {row[5]:.1f}\n")
        else:
            print(f"❌ No student found with roll number '{roll_number}'")

    # ── UPDATE ────────────────────────────────────────────────
    def update_student(self, roll_number, field, new_value):
        """Updates a specific field of a student record."""
        allowed_fields = ["name", "department", "year", "gpa"]
        if field not in allowed_fields:
            print(f"❌ Cannot update field '{field}'. Allowed: {allowed_fields}")
            return

        with self.db:
            self.db.cursor.execute(
                f"UPDATE students SET {field} = ? WHERE roll_number = ?",
                (new_value, roll_number)
            )
            self.db.commit()
            if self.db.cursor.rowcount > 0:
                print(f"✅ Updated '{field}' for roll number '{roll_number}'")
            else:
                print(f"❌ No student found with roll number '{roll_number}'")

    # ── DELETE ────────────────────────────────────────────────
    def delete_student(self, roll_number):
        """Deletes a student record."""
        with self.db:
            self.db.cursor.execute(
                "DELETE FROM students WHERE roll_number = ?", (roll_number,)
            )
            self.db.commit()
            if self.db.cursor.rowcount > 0:
                print(f"✅ Student with roll number '{roll_number}' deleted.")
            else:
                print(f"❌ No student found with roll number '{roll_number}'")

    # ── STATS ─────────────────────────────────────────────────
    def show_stats(self):
        """Shows summary statistics."""
        with self.db:
            self.db.cursor.execute("SELECT COUNT(*), AVG(gpa), MAX(gpa), MIN(gpa) FROM students")
            stats = self.db.cursor.fetchone()

        if stats[0] == 0:
            print("No data available.")
            return

        print("\n========== STATISTICS ==========")
        print(f"Total Students : {stats[0]}")
        print(f"Average GPA    : {stats[1]:.2f}")
        print(f"Highest GPA    : {stats[2]:.1f}")
        print(f"Lowest GPA     : {stats[3]:.1f}")
        print("================================\n")
