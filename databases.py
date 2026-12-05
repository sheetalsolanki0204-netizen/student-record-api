import sqlite3

def get_connection():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_connection()
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            grade TEXT NOT NULL,
            email TEXT PRIMARY KEY
        )
    ''')
    conn.commit()
    conn.close()
    
create_table()
