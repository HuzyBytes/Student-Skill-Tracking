from fastapi import APIRouter, HTTPException, status
from app.schemas.schemas import StudentCreate, StudentUpdate, StudentResponse
from app.services import students_service, skills_service

router = APIRouter(tags=["Students"])

@router.post("/students", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    if student.age < 15 or student.age > 100:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Age must be between 15 and 100.")
    if not (student.email.endswith("@gmail.com") or student.email.endswith("@hotmail.com")):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email must end with @gmail.com or @hotmail.com.")
    return students_service.create_student(student.name, student.email, student.age)

@router.get("/students", response_model=list[StudentResponse])
def get_all_students():
    return students_service.get_all_students()

@router.get("/students/{student_id}", response_model=StudentResponse)
def get_student_by_id(student_id: int):
    student = students_service.get_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found.")
    return student

@router.put("/students/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student_update: StudentUpdate):
    student = students_service.get_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")
    return students_service.update_student(student, student_update.name, student_update.email, student_update.age)

@router.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    student =students_service.get_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found.")
    students_service.delete_student(student)

@router.post("/students/{student_id}/skills", status_code=status.HTTP_200_OK)
def assign_skill_to_student(student_id: int, skill_id: int, proficiency: int, assessment_score: int):
    student = students_service.get_student_by_id(student_id)
    if not student:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found.")
    skill = skills_service.get_skill_by_id(skill_id)
    if not skill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Skill not found.")
    if proficiency < 1 or proficiency > 5:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Proficiency must be between 1 and 5.")
    if assessment_score < 0 or assessment_score > 100:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Assessment score must be between 0 and 100.")
    students_service.add_skill_to_student(student, skill, proficiency, assessment_score)