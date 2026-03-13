from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    id: int

students = {
    1: {"name": "user1", "age": 20},
    2: {"name": "user2", "age": 25},
    3: {"name": "govardhan", "age": 29}
}

@app.get("/")
def home():
    return {"message": "Welcome to Student API"}


@app.get("/students")
def get_all_students():
    return students

@app.post("/students/{student_id}")
def add_student(student_id: int, name: str, age: int):
    students[student_id] = {'name': name, 'age': age}
    return students[student_id]

# @app.post("/students/{student_id}")
# def add_student(student: Student):
#     students.append(student)
#     return student

@app.put("/students/{student_id}")
def update_student(student_id: int, name: str, age: int):
    students[student_id] = {"name": name, "age": age}
    return students[student_id]

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    del students[student_id]
    return {"message": "Student deleted"}

