from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


# Student schema
# StudentBase is the base schema for student
class StudentBase(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    email: EmailStr
    department: str = Field(min_length=2, max_length=50)


class StudentCreate(StudentBase):
    pass


class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    email: EmailStr | None = None
    department: str | None = Field(default=None, min_length=2, max_length=50)


# data FastAPI sends back to the client after getting data from the database.
class StudentResponse(StudentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Course schema
# course base is the base schema other class can inherit from it
class CourseBase(BaseModel):
    course_name: str = Field(min_length=3, max_length=100)
    course_code: str = Field(min_length=2, max_length=20)


class CourseCreate(CourseBase):
    pass


class CourseUpdate(BaseModel):
    course_name: str | None = Field(default=None, min_length=3, max_length=100)
    course_code: str | None = Field(default=None, min_length=2, max_length=20)


class CourseResponse(CourseBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Enrollment schema

class EnrollmentBase(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)


class EnrollmentCreate(EnrollmentBase):
    pass


class EnrollmentResponse(EnrollmentBase):
    id: int
    enrolled_at: datetime

    class Config:
        from_attributes = True

    """from attributes true means it tells pydantic when returning object
    access the data using dot notation instead of expecting dictionary
    Don't expect a dictionary. Read values from object attributes."""