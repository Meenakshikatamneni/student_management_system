# 🎓 Student Management System — Python + SQLite

A CRUD-based Student Management System built using **Python, SQLite, and Object-Oriented Programming (OOP)**. Supports adding, viewing, searching, updating, and deleting student records via a clean CLI interface.

---

## 📌 Features
- ➕ Add new student records
- 📋 View all students in a formatted table
- 🔍 Search student by roll number
- ✏️ Update any student field
- 🗑️ Delete student records
- 📊 View statistics (avg GPA, highest, lowest)
- 🧪 Demo mode with sample data
- 🔒 Input validation for year and GPA fields

---

## 🛠️ Tech Stack
| Layer | Technology |
|---|---|
| Language | Python 3.10+ |
| Database | SQLite (built-in) |
| Architecture | OOP (StudentManager, Database classes) |
| Interface | CLI (Command Line) |

> ✅ No external libraries needed — runs with plain Python!

---

## 📁 Project Structure
```
student_management/
│
├── main.py         # CLI interface and menu
├── student.py      # StudentManager class with CRUD operations
├── database.py     # Database connection and table management
├── requirements.txt
└── README.md
```

---

## ⚙️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/student-management-system.git
cd student-management-system
```

### 2. Run directly — no install needed!
```bash
python main.py
```

---

## 💬 Sample Output
```
========================================
  Student Management System
  Powered by Python + SQLite
========================================

Load demo data? (yes/no): yes

[DEMO] Loading sample student data...
✅ Student 'Vindhya Meenakshi' added successfully!
✅ Student 'Priya Sharma' added successfully!
✅ Student 'Anjali Reddy' added successfully!

=========================================================================
ID    Name                 Roll No      Department      Year   GPA
=========================================================================
1     Anjali Reddy         EC2022001    ECE             3      9.1
2     Divya Lakshmi        CS2022003    CSE             3      8.9
3     Vindhya Meenakshi    CS2022001    CSE             3      8.4
4     Priya Sharma         CS2022002    CSE             3      7.8
5     Sai Kumar            ME2022001    MECH            3      7.2
=========================================================================
Total Students: 5

========== STATISTICS ==========
Total Students : 5
Average GPA    : 8.28
Highest GPA    : 9.1
Lowest GPA     : 7.2
================================
```

---

## 🏗️ OOP Design
```
Database        → Handles SQLite connection (context manager)
Student         → Data model representing one student
StudentManager  → CRUD logic using Database class
main.py         → CLI menu connecting user to StudentManager
```

---

## 👩‍💻 Author
**Vindhya Meenakshi Katamneni**  
B.Tech CSE | 2026 Passout  
📧 meenakshikatamneni@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/meenakshikatamneni)
