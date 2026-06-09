# Student Management API

A simple FastAPI project for managing student records using SQLite and SQLAlchemy.

## Features

- Add Student
- Get All Students
- Update Student
- Delete Student

## Technologies Used

- FastAPI
- SQLAlchemy
- SQLite
- Pydantic

## Installation

```bash
pip install -r requirements.txt
```

## Run Project

```bash
uvicorn main:app --reload
```

## API Endpoints

### Add Student
POST /students

### Get All Students
GET /students

### Update Student
PUT /students/{student_id}

### Delete Student
DELETE /students/{student_id}

## Author

Gautam Parmar