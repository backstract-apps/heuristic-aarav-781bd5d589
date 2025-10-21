from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def put_teachers_id(db: Session, raw_data: schemas.PutTeachersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    employee_id_number: str = raw_data.employee_id_number
    hire_date: datetime.date = raw_data.hire_date
    department: str = raw_data.department
    qualification: str = raw_data.qualification
    is_full_time: int = raw_data.is_full_time
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))
    teachers_edited_record = query.first()

    if teachers_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "hire_date": hire_date,
            "created_at": created_at,
            "department": department,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_full_time": is_full_time,
            "qualification": qualification,
            "employee_id_number": employee_id_number,
        }.items():
            setattr(teachers_edited_record, key, value)

        db.commit()
        db.refresh(teachers_edited_record)

        teachers_edited_record = (
            teachers_edited_record.to_dict()
            if hasattr(teachers_edited_record, "to_dict")
            else vars(teachers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_edited_record": teachers_edited_record},
    }
    return res


async def get_assignments_id(db: Session, id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))

    assignments_one = query.first()

    assignments_one = (
        (
            assignments_one.to_dict()
            if hasattr(assignments_one, "to_dict")
            else vars(assignments_one)
        )
        if assignments_one
        else assignments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_one": assignments_one},
    }
    return res


async def post_assignments(db: Session, raw_data: schemas.PostAssignments):
    course_id: int = raw_data.course_id
    teacher_id: int = raw_data.teacher_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_date: str = raw_data.due_date
    max_points: int = raw_data.max_points
    assignment_type: str = raw_data.assignment_type
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "title": title,
        "due_date": due_date,
        "course_id": course_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "max_points": max_points,
        "teacher_id": teacher_id,
        "updated_at": updated_at,
        "description": description,
        "assignment_type": assignment_type,
    }
    new_assignments = models.Assignments(**record_to_be_added)
    db.add(new_assignments)
    db.commit()
    db.refresh(new_assignments)
    assignments_inserted_record = new_assignments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_inserted_record": assignments_inserted_record},
    }
    return res


async def post_students(db: Session, raw_data: schemas.PostStudents):
    user_id: int = raw_data.user_id
    student_id_number: str = raw_data.student_id_number
    date_of_birth: datetime.date = raw_data.date_of_birth
    admission_date: datetime.date = raw_data.admission_date
    current_grade_level: int = raw_data.current_grade_level
    parent_guardian_name: str = raw_data.parent_guardian_name
    emergency_contact: str = raw_data.emergency_contact
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "user_id": user_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "date_of_birth": date_of_birth,
        "admission_date": admission_date,
        "emergency_contact": emergency_contact,
        "student_id_number": student_id_number,
        "current_grade_level": current_grade_level,
        "parent_guardian_name": parent_guardian_name,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def post_courses(db: Session, raw_data: schemas.PostCourses):
    course_name: str = raw_data.course_name
    course_code: str = raw_data.course_code
    description: str = raw_data.description
    credits: float = raw_data.credits
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "credits": credits,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "course_code": course_code,
        "course_name": course_name,
        "description": description,
    }
    new_courses = models.Courses(**record_to_be_added)
    db.add(new_courses)
    db.commit()
    db.refresh(new_courses)
    courses_inserted_record = new_courses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_inserted_record": courses_inserted_record},
    }
    return res


async def put_enrollments_id(db: Session, raw_data: schemas.PutEnrollmentsId):
    id: int = raw_data.id
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date
    status: str = raw_data.status
    final_grade_letter: str = raw_data.final_grade_letter
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))
    enrollments_edited_record = query.first()

    if enrollments_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "course_id": course_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "student_id": student_id,
            "updated_at": updated_at,
            "enrollment_date": enrollment_date,
            "final_grade_letter": final_grade_letter,
        }.items():
            setattr(enrollments_edited_record, key, value)

        db.commit()
        db.refresh(enrollments_edited_record)

        enrollments_edited_record = (
            enrollments_edited_record.to_dict()
            if hasattr(enrollments_edited_record, "to_dict")
            else vars(enrollments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_edited_record": enrollments_edited_record},
    }
    return res


async def delete_teachers_id(db: Session, id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        teachers_deleted = record_to_delete.to_dict()
    else:
        teachers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_deleted": teachers_deleted},
    }
    return res


async def get_teachers(db: Session):

    query = db.query(models.Teachers)

    teachers_all = query.all()
    teachers_all = (
        [new_data.to_dict() for new_data in teachers_all]
        if teachers_all
        else teachers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_all": teachers_all},
    }
    return res


async def put_grades_id(db: Session, raw_data: schemas.PutGradesId):
    id: int = raw_data.id
    enrollment_id: int = raw_data.enrollment_id
    assignment_id: int = raw_data.assignment_id
    score_received: float = raw_data.score_received
    grade_letter: str = raw_data.grade_letter
    feedback: str = raw_data.feedback
    graded_by_user_id: int = raw_data.graded_by_user_id
    submission_date: str = raw_data.submission_date
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))
    grades_edited_record = query.first()

    if grades_edited_record:
        for key, value in {
            "id": id,
            "feedback": feedback,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "grade_letter": grade_letter,
            "assignment_id": assignment_id,
            "enrollment_id": enrollment_id,
            "score_received": score_received,
            "submission_date": submission_date,
            "graded_by_user_id": graded_by_user_id,
        }.items():
            setattr(grades_edited_record, key, value)

        db.commit()
        db.refresh(grades_edited_record)

        grades_edited_record = (
            grades_edited_record.to_dict()
            if hasattr(grades_edited_record, "to_dict")
            else vars(grades_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_edited_record": grades_edited_record},
    }
    return res


async def delete_grades_id(db: Session, id: int):

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        grades_deleted = record_to_delete.to_dict()
    else:
        grades_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_deleted": grades_deleted},
    }
    return res


async def delete_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        enrollments_deleted = record_to_delete.to_dict()
    else:
        enrollments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_deleted": enrollments_deleted},
    }
    return res


async def get_teachers_id(db: Session, id: int):

    query = db.query(models.Teachers)
    query = query.filter(and_(models.Teachers.id == id))

    teachers_one = query.first()

    teachers_one = (
        (
            teachers_one.to_dict()
            if hasattr(teachers_one, "to_dict")
            else vars(teachers_one)
        )
        if teachers_one
        else teachers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_one": teachers_one},
    }
    return res


async def get_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    courses_one = query.first()

    courses_one = (
        (
            courses_one.to_dict()
            if hasattr(courses_one, "to_dict")
            else vars(courses_one)
        )
        if courses_one
        else courses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_one": courses_one},
    }
    return res


async def post_teachers(db: Session, raw_data: schemas.PostTeachers):
    user_id: int = raw_data.user_id
    employee_id_number: str = raw_data.employee_id_number
    hire_date: datetime.date = raw_data.hire_date
    department: str = raw_data.department
    qualification: str = raw_data.qualification
    is_full_time: int = raw_data.is_full_time
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "user_id": user_id,
        "hire_date": hire_date,
        "created_at": created_at,
        "department": department,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_full_time": is_full_time,
        "qualification": qualification,
        "employee_id_number": employee_id_number,
    }
    new_teachers = models.Teachers(**record_to_be_added)
    db.add(new_teachers)
    db.commit()
    db.refresh(new_teachers)
    teachers_inserted_record = new_teachers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"teachers_inserted_record": teachers_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "role_id": role_id,
            "username": username,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "phone_number": phone_number,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def post_enrollments(db: Session, raw_data: schemas.PostEnrollments):
    student_id: int = raw_data.student_id
    course_id: int = raw_data.course_id
    enrollment_date: datetime.date = raw_data.enrollment_date
    status: str = raw_data.status
    final_grade_letter: str = raw_data.final_grade_letter
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "course_id": course_id,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "student_id": student_id,
        "updated_at": updated_at,
        "enrollment_date": enrollment_date,
        "final_grade_letter": final_grade_letter,
    }
    new_enrollments = models.Enrollments(**record_to_be_added)
    db.add(new_enrollments)
    db.commit()
    db.refresh(new_enrollments)
    enrollments_inserted_record = new_enrollments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_inserted_record": enrollments_inserted_record},
    }
    return res


async def get_courses(db: Session):

    query = db.query(models.Courses)

    courses_all = query.all()
    courses_all = (
        [new_data.to_dict() for new_data in courses_all] if courses_all else courses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_all": courses_all},
    }
    return res


async def delete_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def delete_assignments_id(db: Session, id: int):

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assignments_deleted = record_to_delete.to_dict()
    else:
        assignments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_deleted": assignments_deleted},
    }
    return res


async def get_grades_id(db: Session, id: int):

    query = db.query(models.Grades)
    query = query.filter(and_(models.Grades.id == id))

    grades_one = query.first()

    grades_one = (
        (grades_one.to_dict() if hasattr(grades_one, "to_dict") else vars(grades_one))
        if grades_one
        else grades_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_one": grades_one},
    }
    return res


async def post_grades(db: Session, raw_data: schemas.PostGrades):
    enrollment_id: int = raw_data.enrollment_id
    assignment_id: int = raw_data.assignment_id
    score_received: float = raw_data.score_received
    grade_letter: str = raw_data.grade_letter
    feedback: str = raw_data.feedback
    graded_by_user_id: int = raw_data.graded_by_user_id
    submission_date: str = raw_data.submission_date
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "feedback": feedback,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "grade_letter": grade_letter,
        "assignment_id": assignment_id,
        "enrollment_id": enrollment_id,
        "score_received": score_received,
        "submission_date": submission_date,
        "graded_by_user_id": graded_by_user_id,
    }
    new_grades = models.Grades(**record_to_be_added)
    db.add(new_grades)
    db.commit()
    db.refresh(new_grades)
    grades_inserted_record = new_grades.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_inserted_record": grades_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone_number: str = raw_data.phone_number
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "email": email,
        "status": status,
        "role_id": role_id,
        "username": username,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "phone_number": phone_number,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_assignments(db: Session):

    query = db.query(models.Assignments)

    assignments_all = query.all()
    assignments_all = (
        [new_data.to_dict() for new_data in assignments_all]
        if assignments_all
        else assignments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_all": assignments_all},
    }
    return res


async def delete_courses_id(db: Session, id: int):

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        courses_deleted = record_to_delete.to_dict()
    else:
        courses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_deleted": courses_deleted},
    }
    return res


async def get_grades(db: Session):

    query = db.query(models.Grades)

    grades_all = query.all()
    grades_all = (
        [new_data.to_dict() for new_data in grades_all] if grades_all else grades_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"grades_all": grades_all},
    }
    return res


async def get_enrollments(db: Session):

    query = db.query(models.Enrollments)

    enrollments_all = query.all()
    enrollments_all = (
        [new_data.to_dict() for new_data in enrollments_all]
        if enrollments_all
        else enrollments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_all": enrollments_all},
    }
    return res


async def get_students_id(db: Session, id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def get_enrollments_id(db: Session, id: int):

    query = db.query(models.Enrollments)
    query = query.filter(and_(models.Enrollments.id == id))

    enrollments_one = query.first()

    enrollments_one = (
        (
            enrollments_one.to_dict()
            if hasattr(enrollments_one, "to_dict")
            else vars(enrollments_one)
        )
        if enrollments_one
        else enrollments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"enrollments_one": enrollments_one},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def put_students_id(db: Session, raw_data: schemas.PutStudentsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    student_id_number: str = raw_data.student_id_number
    date_of_birth: datetime.date = raw_data.date_of_birth
    admission_date: datetime.date = raw_data.admission_date
    current_grade_level: int = raw_data.current_grade_level
    parent_guardian_name: str = raw_data.parent_guardian_name
    emergency_contact: str = raw_data.emergency_contact
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.id == id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "date_of_birth": date_of_birth,
            "admission_date": admission_date,
            "emergency_contact": emergency_contact,
            "student_id_number": student_id_number,
            "current_grade_level": current_grade_level,
            "parent_guardian_name": parent_guardian_name,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def put_courses_id(db: Session, raw_data: schemas.PutCoursesId):
    id: int = raw_data.id
    course_name: str = raw_data.course_name
    course_code: str = raw_data.course_code
    description: str = raw_data.description
    credits: float = raw_data.credits
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Courses)
    query = query.filter(and_(models.Courses.id == id))
    courses_edited_record = query.first()

    if courses_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "credits": credits,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "course_code": course_code,
            "course_name": course_name,
            "description": description,
        }.items():
            setattr(courses_edited_record, key, value)

        db.commit()
        db.refresh(courses_edited_record)

        courses_edited_record = (
            courses_edited_record.to_dict()
            if hasattr(courses_edited_record, "to_dict")
            else vars(courses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"courses_edited_record": courses_edited_record},
    }
    return res


async def put_assignments_id(db: Session, raw_data: schemas.PutAssignmentsId):
    id: int = raw_data.id
    course_id: int = raw_data.course_id
    teacher_id: int = raw_data.teacher_id
    title: str = raw_data.title
    description: str = raw_data.description
    due_date: str = raw_data.due_date
    max_points: int = raw_data.max_points
    assignment_type: str = raw_data.assignment_type
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Assignments)
    query = query.filter(and_(models.Assignments.id == id))
    assignments_edited_record = query.first()

    if assignments_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "due_date": due_date,
            "course_id": course_id,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "max_points": max_points,
            "teacher_id": teacher_id,
            "updated_at": updated_at,
            "description": description,
            "assignment_type": assignment_type,
        }.items():
            setattr(assignments_edited_record, key, value)

        db.commit()
        db.refresh(assignments_edited_record)

        assignments_edited_record = (
            assignments_edited_record.to_dict()
            if hasattr(assignments_edited_record, "to_dict")
            else vars(assignments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assignments_edited_record": assignments_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res
