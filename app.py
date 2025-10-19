from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# --------------------------
# Helper Function
# --------------------------
def get_db_connection():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn

# --------------------------
# Home - View All Students
# --------------------------
@app.route('/')
def index():
    conn = get_db_connection()
    students = conn.execute("SELECT * FROM students").fetchall()
    conn.close()
    return render_template('index.html', students=students)

# --------------------------
# Add New Student
# --------------------------
@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        marks = request.form['marks']
        grade = request.form['grade']

        conn = get_db_connection()
        conn.execute("INSERT INTO students (name, age, grade, marks) VALUES (?, ?, ?, ?)",
                     (name, age, grade, marks))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    return render_template('add.html')

# --------------------------
# View One Student Details
# --------------------------
@app.route('/view/<int:id>')
def view_student(id):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()
    conn.close()
    return render_template('view.html', student=student)

# --------------------------
# Assign / Update Grade
# --------------------------
@app.route('/grade/<int:id>', methods=['GET', 'POST'])
def assign_grade(id):
    conn = get_db_connection()
    student = conn.execute("SELECT * FROM students WHERE id = ?", (id,)).fetchone()

    if request.method == 'POST':
        grade = request.form['grade']
        conn.execute("UPDATE students SET grade = ? WHERE id = ?", (grade, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template('grade.html', student=student)

# --------------------------
# Calculate Average Marks
# --------------------------
@app.route('/average')
def average_marks():
    conn = get_db_connection()
    avg = conn.execute("SELECT AVG(marks) AS avg_marks FROM students").fetchone()['avg_marks']
    conn.close()
    return render_template('average.html', avg=avg)

# --------------------------
# Run App
# --------------------------
if __name__ == '__main__':
    app.run(debug=True)

