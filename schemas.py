from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    user_id: Optional[int]=None
    student_id_number: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    admission_date: Optional[datetime.date]=None
    current_grade_level: Optional[int]=None
    parent_guardian_name: Optional[str]=None
    emergency_contact: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadStudents(BaseModel):
    user_id: Optional[int]=None
    student_id_number: Optional[str]=None
    date_of_birth: Optional[datetime.date]=None
    admission_date: Optional[datetime.date]=None
    current_grade_level: Optional[int]=None
    parent_guardian_name: Optional[str]=None
    emergency_contact: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Teachers(BaseModel):
    user_id: Optional[int]=None
    employee_id_number: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    department: Optional[str]=None
    qualification: Optional[str]=None
    is_full_time: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadTeachers(BaseModel):
    user_id: Optional[int]=None
    employee_id_number: Optional[str]=None
    hire_date: Optional[datetime.date]=None
    department: Optional[str]=None
    qualification: Optional[str]=None
    is_full_time: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Courses(BaseModel):
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadCourses(BaseModel):
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Enrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    status: Optional[str]=None
    final_grade_letter: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[datetime.date]=None
    status: Optional[str]=None
    final_grade_letter: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Assignments(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    max_points: Optional[int]=None
    assignment_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadAssignments(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[Any]=None
    max_points: Optional[int]=None
    assignment_type: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Grades(BaseModel):
    enrollment_id: Optional[int]=None
    assignment_id: Optional[int]=None
    score_received: Optional[float]=None
    grade_letter: Optional[str]=None
    feedback: Optional[str]=None
    graded_by_user_id: Optional[int]=None
    submission_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadGrades(BaseModel):
    enrollment_id: Optional[int]=None
    assignment_id: Optional[int]=None
    score_received: Optional[float]=None
    grade_letter: Optional[str]=None
    feedback: Optional[str]=None
    graded_by_user_id: Optional[int]=None
    submission_date: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True




class PutTeachersId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    employee_id_number: Optional[str]=None
    hire_date: Optional[Any]=None
    department: Optional[str]=None
    qualification: Optional[str]=None
    is_full_time: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostAssignments(BaseModel):
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[str]=None
    max_points: Optional[int]=None
    assignment_type: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    user_id: Optional[int]=None
    student_id_number: Optional[str]=None
    date_of_birth: Optional[Any]=None
    admission_date: Optional[Any]=None
    current_grade_level: Optional[int]=None
    parent_guardian_name: Optional[str]=None
    emergency_contact: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostCourses(BaseModel):
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutEnrollmentsId(BaseModel):
    id: Optional[int]=None
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    status: Optional[str]=None
    final_grade_letter: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutGradesId(BaseModel):
    id: Optional[int]=None
    enrollment_id: Optional[int]=None
    assignment_id: Optional[int]=None
    score_received: Optional[Any]=None
    grade_letter: Optional[str]=None
    feedback: Optional[str]=None
    graded_by_user_id: Optional[int]=None
    submission_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostTeachers(BaseModel):
    user_id: Optional[int]=None
    employee_id_number: Optional[str]=None
    hire_date: Optional[Any]=None
    department: Optional[str]=None
    qualification: Optional[str]=None
    is_full_time: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostEnrollments(BaseModel):
    student_id: Optional[int]=None
    course_id: Optional[int]=None
    enrollment_date: Optional[Any]=None
    status: Optional[str]=None
    final_grade_letter: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostGrades(BaseModel):
    enrollment_id: Optional[int]=None
    assignment_id: Optional[int]=None
    score_received: Optional[Any]=None
    grade_letter: Optional[str]=None
    feedback: Optional[str]=None
    graded_by_user_id: Optional[int]=None
    submission_date: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone_number: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutStudentsId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    student_id_number: Optional[str]=None
    date_of_birth: Optional[Any]=None
    admission_date: Optional[Any]=None
    current_grade_level: Optional[int]=None
    parent_guardian_name: Optional[str]=None
    emergency_contact: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutCoursesId(BaseModel):
    id: Optional[int]=None
    course_name: Optional[str]=None
    course_code: Optional[str]=None
    description: Optional[str]=None
    credits: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutAssignmentsId(BaseModel):
    id: Optional[int]=None
    course_id: Optional[int]=None
    teacher_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    due_date: Optional[str]=None
    max_points: Optional[int]=None
    assignment_type: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

