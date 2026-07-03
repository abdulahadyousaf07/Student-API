from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students = []

class Student(BaseModel):
    name: str
    age: int

@app.post("/students")
def add_student(student: Student):
    students.append(student)
    return {"message": "Student added"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{index}")
def get_student(index: int):
    return students[index]

@app.delete("/students/{index}")
def delete_student(index: int):
    students.pop(index)
    return {"message": "Deleted"}