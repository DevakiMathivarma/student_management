from sqlalchemy import Column, Integer, String, DateTime,ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from app.db import Base


class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    department = Column(String(100), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    """relationship() creates the connection in Python objects.
    parameters related model,two-way relationship,delete behaviour,loading strategy
    cascade-automatically deletes related records when a parent is deleted.
    back_populates → makes the navigation work both ways."""

    enrollments = relationship(
        "Enrollment",
        back_populates="student",
        cascade="all, delete"
    )

class Course(Base):

    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)

    course_name = Column(String(100), nullable=False)

    course_code = Column(String(50), unique=True, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    enrollments = relationship(
        "Enrollment",
        back_populates="course",
        cascade="all, delete"
    )


class Enrollment(Base):

    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)

# ForeignKey() creates the connection in the database.

    student_id = Column(
        Integer,
        ForeignKey("students.id"),
        nullable=False
    )

    course_id = Column(
        Integer,
        ForeignKey("courses.id"),
        nullable=False
    )

    enrolled_at = Column(DateTime, default=datetime.utcnow)

    student = relationship(
        "Student",
        back_populates="enrollments"
    )

    course = relationship(
        "Course",
        back_populates="enrollments"
    )