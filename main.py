from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3

app = FastAPI()

# Frontend bilan bog'lanishga ruxsat berish
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ma'lumotlar bazasini yaratish
def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL,
            payment_status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Ma'lumot modeli
class Student(BaseModel):
    full_name: str
    phone: str
    course: str
    payment_status: str

# Asosiy sahifani ochish
@app.get("/")
def read_root():
    return FileResponse("index.html")

# Barcha talabalarni olish
@app.get("/api/students")
def get_students():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

# Yangi talaba qo'shish
@app.post("/api/students")
def add_student(student: Student):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (full_name, phone, course, payment_status) VALUES (?, ?, ?, ?)",
        (student.full_name, student.phone, student.course, student.payment_status)
    )
    conn.commit()
    conn.close()
    return {"message": "Talaba muvaffaqiyatli qo'shildi!"}

# Talabani o'chirish
@app.delete("/api/students/{student_id}")
def delete_student(student_id: int):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    return {"message": "Talaba o'chirildi"}
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import sqlite3

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def init_db():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            course TEXT NOT NULL,
            payment_status TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

class Student(BaseModel):
    full_name: str
    phone: str
    course: str
    payment_status: str

@app.get("/")
def read_root():
    return FileResponse("index.html")

@app.get("/api/students")
def get_students():
    conn = sqlite3.connect("students.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/api/students")
def add_student(student: Student):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (full_name, phone, course, payment_status) VALUES (?, ?, ?, ?)",
        (student.full_name, student.phone, student.course, student.payment_status)
    )
    conn.commit()
    conn.close()
    return {"message": "Qo'shildi"}

@app.put("/api/students/{student_id}/toggle")
def toggle_payment(student_id: int):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("SELECT payment_status FROM students WHERE id = ?", (student_id,))
    row = cursor.fetchone()
    if row:
        new_status = "To'langan" if row[0] == "Qarzdor" else "Qarzdor"
        cursor.execute("UPDATE students SET payment_status = ? WHERE id = ?", (new_status, student_id))
        conn.commit()
    conn.close()
    return {"message": "Yangilandi"}

@app.delete("/api/students/{student_id}")
def delete_student(student_id: int):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
    conn.commit()
    conn.close()
    return {"message": "O'chirildi"}
