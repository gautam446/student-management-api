from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./students.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)

Base = declarative_base()


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    age = Column(Integer)
    course = Column(String)


Base.metadata.create_all(bind=engine)


class StudentCreate(BaseModel):
    name: str
    age: int
    course: str


app = FastAPI()


@app.post("/students")
def add_student(student: StudentCreate):
    db = SessionLocal()

    new_student = Student(
        name=student.name,
        age=student.age,
        course=student.course
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    db.close()

    return new_student


@app.get("/students")
def get_students():
    db = SessionLocal()
    students = db.query(Student).all()
    db.close()

    return students


@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):
    db = SessionLocal()

    data = db.query(Student).filter(Student.id == student_id).first()

    if not data:
        raise HTTPException(status_code=404, detail="Student not found")

    data.name = student.name
    data.age = student.age
    data.course = student.course

    db.commit()
    db.refresh(data)
    db.close()

    return data


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    db = SessionLocal()

    data = db.query(Student).filter(Student.id == student_id).first()

    if not data:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(data)
    db.commit()
    db.close()

    return {"message": "Student deleted successfully"}