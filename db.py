import sqlite3
import os

# Initialize database (SQLite)
DB_PATH = 'violations.db'

def init_db():
    """Create tables if they don't exist."""
    if not os.path.exists(DB_PATH):
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE violations (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            label TEXT,
                            plate TEXT,
                            owner TEXT,
                            fine INTEGER,
                            date TEXT,
                            time TEXT,
                            image_path TEXT)''')
        conn.commit()
        conn.close()

def log_violation(label, plate, owner, fine, date, time, image_path):
    """Insert a new violation record into the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''INSERT INTO violations (label, plate, owner, fine, date, time, image_path)
                      VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                   (label, plate, owner, fine, date, time, image_path))
    conn.commit()
    conn.close()

def get_all_violations():
    """Retrieve all violations from the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM violations')
    rows = cursor.fetchall()
    conn.close()
    return rows
