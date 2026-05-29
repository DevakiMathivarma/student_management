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


# create student
# db: Session = Depends(get_db) Creates database connection. without it this will db doesn't exist.
# response_model = studentResponse tells fastapi Whatever this function returns, convert it into the StudentResponse schema before sending it to the client.

@app.post("/students", response_model=StudentResponse)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):

    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_student = Student(
        name=student.name,
        email=student.email,
        department=student.department
    )
    # new_student exists in python memory not in db so adding the newstudent to session it is not saved to db only marked for insertion
    db.add(new_student)
    # Actually saves the data into the database.
    db.commit()
    # reload the object from the database after saving it,it fetches the latest row from the database and updates the Python object.
    db.refresh(new_student)

    return new_student

# Getting all students
@app.get("/students",response_model=list[StudentResponse])
def get_students( db: Session = Depends(get_db)):

    students = db.query(Student).all()

    return students

# getting single student
@app.get( "/students/{student_id}", response_model=StudentResponse)
def get_student(student_id: int,db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student

# updating student
@app.put("/students/{student_id}",response_model=StudentResponse)
def update_student(student_id: int,student_data: StudentUpdate,db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    if student_data.email:

        existing_student = db.query(Student).filter(
            Student.email == student_data.email,
            Student.id != student_id
        ).first()

        if existing_student:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )
    # model_dump --> Converts Pydantic object to dictionary.
    # exclude_unset=True -->uses only the fields that user sent 
    update_data = student_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(student, key, value)
    # Because we don't know which fields user sent, setattr() handles all cases dynamically.

    db.commit()
    db.refresh(student)

    return student

# delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int,db: Session = Depends(get_db)):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Student deleted successfully"
    }


# creating course
@app.post("/courses", response_model=CourseResponse)
def create_course(course: CourseCreate,db: Session = Depends(get_db)):

    # checking if course code already exists
    existing_course = db.query(Course).filter(
        Course.course_code == course.course_code
    ).first()

    if existing_course:
        raise HTTPException(
            status_code=400,
            detail="Course code already exists"
        )

    new_course = Course(
        course_name=course.course_name,
        course_code=course.course_code
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course

# getting all courses
@app.get("/courses",response_model=list[CourseResponse])
def get_courses(  db: Session = Depends(get_db)):

    courses = db.query(Course).all()
    # .all() always returns a list.

    return courses

# getting single course
@app.get("/courses/{course_id}",response_model=CourseResponse)
def get_course( course_id: int, db: Session = Depends(get_db)):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    return course

# updating course
@app.put("/courses/{course_id}",response_model=CourseResponse)
def update_course(course_id: int, course_data: CourseUpdate, db: Session = Depends(get_db)):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    # checking duplicate course code
    if course_data.course_code:

        existing_course = db.query(Course).filter(
            Course.course_code == course_data.course_code,
            Course.id != course_id
            # Ignore the current course being updated. look for Any OTHER course having the same code 
        ).first()

        if existing_course:
            raise HTTPException(
                status_code=400,
                detail="Course code already exists"
            )

    update_data = course_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(course, key, value)

    db.commit()
    db.refresh(course)

    return course

# deleting course
@app.delete("/courses/{course_id}")
def delete_course(course_id: int,db: Session = Depends(get_db)):

    course = db.query(Course).filter(
        Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    db.delete(course)
    db.commit()

    return {
        "message": "Course deleted successfully"
    }

# enrolling student in course
@app.post("/enrollments", response_model=EnrollmentResponse)
def enroll_student(enrollment: EnrollmentCreate, db: Session = Depends(get_db)):

    # checking if student exists
    student = db.query(Student).filter(
        Student.id == enrollment.student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    # checking if course exists
    course = db.query(Course).filter(
        Course.id == enrollment.course_id
    ).first()

    if not course:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )

    # preventing duplicate enrollment
    existing_enrollment = db.query(Enrollment).filter(
        Enrollment.student_id == enrollment.student_id,
        Enrollment.course_id == enrollment.course_id
    ).first()

    if existing_enrollment:
        raise HTTPException(
            status_code=400,
            detail="Student already enrolled in this course"
        )

    new_enrollment = Enrollment(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment

# getting all enrollments of a student
@app.get("/students/{student_id}/enrollments", response_model=list[EnrollmentResponse])
def get_student_enrollments(student_id: int, db: Session = Depends(get_db)):

    # checking if student exists
    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    enrollments = db.query(Enrollment).filter(
        Enrollment.student_id == student_id
    ).all()

    return enrollments

# getting all enrollments
@app.get("/enrollments", response_model=list[EnrollmentResponse])
def get_enrollments(db: Session = Depends(get_db)):

    enrollments = db.query(Enrollment).all()

    return enrollments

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