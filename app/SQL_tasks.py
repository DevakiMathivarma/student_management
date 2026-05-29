
# --------------SQL TASKS-------------------
from fastapi import FastAPI,Depends, HTTPException
from app.db import engine,Base,SessionLocal
from app.models import *
from app.schemas.schema import *
from sqlalchemy.orm import Session
from sqlalchemy import func

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# getting students enrolled in multiple courses
@app.get("/reports/students/multiple-courses",response_model=list[StudentResponse])
def students_in_multiple_courses(db: Session = Depends(get_db)):

    
    students = (
        db.query(Student)
        .join(Enrollment)
        .group_by(Student.id)
        .having(
            func.count(Enrollment.course_id) > 1
        )
        .all()
    )

    return students

  
# calculating total students in each course
@app.get("/reports/courses/total-students")
def total_students(db: Session = Depends(get_db)):

    courses = (
        db.query(
            Course.id,
            Course.course_name,
            func.count(Enrollment.student_id).label("total_students")
        )
        .outerjoin(Enrollment)
        .group_by(
            Course.id,
            Course.course_name
        )
        .all()
    )

    return [
        {
            "id": course.id,
            "course_name": course.course_name,
            "total_students": course.total_students
        }
        for course in courses
    ]

# finding top enrolled course
@app.get("/reports/courses/top-enrolled")
def top_enrolled_course(db: Session = Depends(get_db)):

    course = (
        db.query(
            Course.id,
            Course.course_name,
            func.count(Enrollment.student_id).label("total_students")
        )
        .join(Enrollment)
        .group_by(
            Course.id,
            Course.course_name
        )
        .order_by(
            func.count(Enrollment.student_id).desc()
        )
        .first()
    )

    if not course:
        raise HTTPException(
            status_code=404,
            detail="No enrollments found"
        )

    return {
        "id": course.id,
        "course_name": course.course_name,
        "total_students": course.total_students
    }

# getting students not enrolled in any course
@app.get(
    "/reports/students/not-enrolled",
    response_model=list[StudentResponse]
)
def students_not_enrolled(db: Session = Depends(get_db)):

    students = (
        db.query(Student)
        .outerjoin(
            Enrollment,
            Student.id == Enrollment.student_id
        )
        .filter(
            Enrollment.student_id == None
        )
        .all()
    )

    return students
# generating department wise student count
@app.get("/reports/students/department-count")
def department_wise_student_count(db: Session = Depends(get_db)):

    departments = (
        db.query(
            Student.department,
            func.count(Student.id).label("total_students")
        )
        .group_by(Student.department)
        .all()
    )

    return [
        {
            "department": department.department,
            "total_students": department.total_students
        }
        for department in departments
    ]