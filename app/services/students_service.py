from app.models.models import Student, Skill, Analytics
from app.db.db import students, analytics, get_next_student_id, get_next_analytics_id

def create_student(name: str, email: str, age: int) -> Student:
    student = Student(
        id = get_next_student_id(),
        name = name,
        email = email,
        age = age
    )
    students.append(student)
    return student

def get_all_students() -> list[Student]:
    return students

def get_student_by_id(student_id: int) -> Student | None:
    return next((s for s in students if s.id == student_id), None)

def update_student(student: Student, name: str | None, email: str | None, age: int | None) -> Student:
    if name is not None:
        student.name = name
    if email is not None:
        student.email = email
    if age is not None:
        student.age = age
    return student

def delete_student(student: Student) -> None:
    students.remove(student)

def add_skill_to_student(student: Student, skill: Skill, proficiency: int, assesment_score: int) -> Analytics:
    analytics_entry = Analytics(
        id= get_next_analytics_id(),
        student_id = student.id,
        skill_id = skill.id,
        proficiency = proficiency,
        assesment_score = assesment_score
    )
    analytics.append(analytics_entry)   
    return analytics_entry