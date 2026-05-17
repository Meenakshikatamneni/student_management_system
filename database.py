"""
database.py
Handles all SQLite database operations using OOP principles.
"""

import sqlite3
import os

DB_NAME = "students.db"


class Database:
    def __init__(self, db_name=DB_NAME):
        self.db_name = db_name
        self.conn    = None
        self.cursor  = None

    def connect(self):
        self.conn   = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()

    def disconnect(self):
        if self.conn:
            self.conn.close()

    def commit(self):
        self.conn.commit()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                name        TEXT    NOT NULL,
                roll_number TEXT    UNIQUE NOT NULL,
                department  TEXT    NOT NULL,
                year        INTEGER NOT NULL,
                gpa         REAL    NOT NULL
            )
        """)
        self.commit()
        print("Database initialized successfully.")

    def __enter__(self):
        self.connect()
        self.create_table()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
