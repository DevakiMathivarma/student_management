# Student Course Management System

## Project Overview

The Student Course Management System is a REST API built using FastAPI, SQLAlchemy, and MySQL. It allows management of students, courses, enrollments, and reporting features.

The application provides CRUD operations for students and courses, enrollment management, and various reports related to students and courses.

---

## Technologies Used

* Python 3.x
* FastAPI
* SQLAlchemy
* MySQL
* Pydantic
* Uvicorn

---

## Features

### Student Management

* Create Student
* View All Students
* View Student By ID
* Update Student
* Delete Student

### Course Management

* Create Course
* View All Courses
* View Course By ID
* Update Course
* Delete Course

### Enrollment Management

* Enroll Student in Course
* View All Enrollments
* Delete Enrollment
* View Student Enrollments

### Reports

* Total Students in Each Course
* Top Enrolled Course
* Students Not Enrolled in Any Course
* Department-wise Student Count

---


## Database Tables

### Students

| Column     | Type     |
| ---------- | -------- |
| id         | Integer  |
| name       | String   |
| email      | String   |
| department | String   |
| created_at | DateTime |

### Courses

| Column      | Type     |
| ----------- | -------- |
| id          | Integer  |
| course_name | String   |
| course_code | String   |
| created_at  | DateTime |

### Enrollments

| Column      | Type     |
| ----------- | -------- |
| id          | Integer  |
| student_id  | Integer  |
| course_id   | Integer  |
| enrolled_at | DateTime |

---

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd project-folder
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux / Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Configuration

Update database credentials in `db.py`.

Example:

```python
DATABASE_URL = "mysql+pymysql://username:password@localhost/student_course_db"
```

Create the database:

```sql
CREATE DATABASE student_course_db;
```

---

## Run Application

```bash
uvicorn main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

ReDoc Documentation:

```text
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

### Students

| Method | Endpoint               |
| ------ | ---------------------- |
| POST   | /students              |
| GET    | /students              |
| GET    | /students/{student_id} |
| PUT    | /students/{student_id} |
| DELETE | /students/{student_id} |

### Courses

| Method | Endpoint             |
| ------ | -------------------- |
| POST   | /courses             |
| GET    | /courses             |
| GET    | /courses/{course_id} |
| PUT    | /courses/{course_id} |
| DELETE | /courses/{course_id} |

### Enrollments

| Method | Endpoint                           |
| ------ | ---------------------------------- |
| POST   | /enrollments                       |
| GET    | /enrollments                       |
| DELETE | /enrollments/{enrollment_id}       |
| GET    | /students/{student_id}/enrollments |

### Reports

| Method | Endpoint                           |
| ------ | ---------------------------------- |
| GET    | /reports/courses/total-students    |
| GET    | /reports/courses/top-enrolled      |
| GET    | /reports/students/not-enrolled     |
| GET    | /reports/students/department-count |

---

## Validation Rules

### Student

* Name minimum 3 characters
* Valid email required
* Department minimum 2 characters

### Course

* Course name minimum 3 characters
* Course code must be unique

### Enrollment

* Student must exist
* Course must exist
* Duplicate enrollment is not allowed

---

## Sample Response

```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "department": "Computer Science",
  "created_at": "2026-05-29T10:00:00"
}
```

---


