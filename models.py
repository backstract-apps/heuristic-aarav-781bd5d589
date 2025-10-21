from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_id = Column(Integer, primary_key=False )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Students(Base):
    __tablename__ = 'students'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    student_id_number = Column(String, primary_key=False )
    date_of_birth = Column(Date, primary_key=False )
    admission_date = Column(Date, primary_key=False )
    current_grade_level = Column(Integer, primary_key=False )
    parent_guardian_name = Column(String, primary_key=False )
    emergency_contact = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Teachers(Base):
    __tablename__ = 'teachers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    employee_id_number = Column(String, primary_key=False )
    hire_date = Column(Date, primary_key=False )
    department = Column(String, primary_key=False )
    qualification = Column(String, primary_key=False )
    is_full_time = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Courses(Base):
    __tablename__ = 'courses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    course_name = Column(String, primary_key=False )
    course_code = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    credits = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Enrollments(Base):
    __tablename__ = 'enrollments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    student_id = Column(Integer, primary_key=False )
    course_id = Column(Integer, primary_key=False )
    enrollment_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    final_grade_letter = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Assignments(Base):
    __tablename__ = 'assignments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    course_id = Column(Integer, primary_key=False )
    teacher_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    due_date = Column(String, primary_key=False )
    max_points = Column(Integer, primary_key=False )
    assignment_type = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Grades(Base):
    __tablename__ = 'grades'
    id = Column(Integer, primary_key=True, autoincrement=True )
    enrollment_id = Column(Integer, primary_key=False )
    assignment_id = Column(Integer, primary_key=False )
    score_received = Column(Float, primary_key=False )
    grade_letter = Column(String, primary_key=False )
    feedback = Column(String, primary_key=False )
    graded_by_user_id = Column(Integer, primary_key=False )
    submission_date = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


