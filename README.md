# Student Records API

A simple Student Records Management REST API built using Python, FastAPI, and SQLite.

## Project Overview

This project allows users to manage student records through API endpoints. It supports all four CRUD operations: Create, Read, Update, and Delete.

Student information is stored in an SQLite database, so records remain saved even after restarting the server.

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- Swagger UI

## Project Structure

```text
student_api/
│
├── main.py
├── databases.py
├── models.py
├── schemas.py
├── requirements.txt
├── students.db
└── .gitignore
```

Note: `students.db` is created locally and excluded from GitHub.

## Features

- Add new student records
- View all student records
- Update existing student information
- Delete student records
- Validate incoming data using Pydantic
- Store records permanently using SQLite

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/students` | Add a student |
| GET | `/students` | View all students |
| PUT | `/students/{student_email}` | Update a student |
| DELETE | `/students/{student_email}` | Delete a student |

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sheetalsolanki0204-netizen/student-record-api.git
```

### 2. Open the project folder

```bash
cd student-record-api
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```bash
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m uvicorn main:app --reload
```

## API Documentation

After starting the server, open:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

You can test all API endpoints using Swagger UI.

## Database

This project uses SQLite to store student information.

The database is created locally. New student records are saved using SQL INSERT operations, and database changes are committed to maintain data persistence.

## Learning Outcomes

- Understanding REST APIs
- Working with FastAPI
- Implementing CRUD operations
- Connecting Python with SQLite
- Validating data using Pydantic
- Testing APIs using Swagger UI
- Using Git and GitHub for version control

## Author

**Sheetal Solanki**

BTech Student | AI/ML Specialization