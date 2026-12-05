from databases import get_connection
from fastapi import FastAPI, HTTPException
app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my first FastAPI application!"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}

@app.get("/branch")
def get_branch(branch: str):
    return {"your_branch": branch}



from pydantic import BaseModel

class StudentCreate(BaseModel):
    name: str
    age: int
    grade: str
    email: str
    

@app.post("/students", status_code=201)
def add_student(student: StudentCreate):

    conn = get_connection()

    try:
        conn.execute(
            """INSERT INTO students (name, age, grade, email)
               VALUES (?, ?, ?, ?)""",
            (student.name, student.age,
             student.grade, student.email)
        )

        conn.commit()

        return {
            "message": "Student added successfully",
            "student": student
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        conn.close()


@app.get("/students")
def get_students():
    conn = get_connection()

    try:
        rows = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

        return {
            "students": [dict(row) for row in rows]
        }

    finally:
        conn.close()


@app.put("/students/{student_email}")
def update_student(student_email: str, student: StudentCreate):
    conn = get_connection()

    try:
        cursor = conn.execute(
            """UPDATE students
               SET name = ?, age = ?, grade = ?, email = ?
               WHERE email = ?""",
            (student.name, student.age, student.grade,
             student.email, student_email)
        )

        conn.commit()

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")

        return {
            "message": "Student updated successfully",
            "student": student
        }

    finally:
        conn.close()

@app.delete("/students/{student_email}")
def delete_student(student_email: str):
    conn = get_connection()

    try:
        cursor = conn.execute(
            "DELETE FROM students WHERE email = ?",
            (student_email,)
        )

        conn.commit()

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")

        return {"message": "Student deleted successfully"}

    finally:
        conn.close()