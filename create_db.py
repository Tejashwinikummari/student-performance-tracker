import sqlite3

# Create the database file directly here
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create the table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT,
    marks REAL
)
""")

# Insert some sample data
students = [
    ("Teja", 20, "A", 88.5),
    ("Khyathi", 21, "B", 76.0),
    ("Pooja", 19, "A+", 92.3)
]
cursor.executemany("INSERT INTO students (name, age, grade, marks) VALUES (?, ?, ?, ?)", students)

conn.commit()
conn.close()
print("✅ Database and table 'students' created successfully in student_tracker_web folder!")
