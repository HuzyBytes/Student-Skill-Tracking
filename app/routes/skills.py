from fastapi import APIRouter, HTTPException, status
from app.schemas.schemas import SkillCreate, SkillResponse, SkillUpdate
from app.services import skills_service


router = APIRouter(tags=["Skills"])

@router.post("/skills", response_model=SkillResponse, status_code=status.HTTP_201_CREATED)
def create_skill(skill: SkillCreate):
    return skills_service.create_skill(skill.name)

@router.get("/skills", response_model=list[SkillResponse])
def get_all_skills():
    return skills_service.get_all_skills()

@router.get("/skills/{skill_id}", response_model=SkillResponse)
def get_skill_by_id(skill_id: int):
    skill = skills_service.get_skill_by_id(skill_id)
    if not skill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Skill not found.")
    return skill

@router.put("/skills/{skill_id}", response_model=SkillResponse)
def update_skill(skill_id: int, skill_update: SkillUpdate):
    updated_skill = skills_service.update_skill(skill_id, skill_update)
    if not updated_skill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Skill not found.")
    return updated_skill

@router.delete("/skills/{skill_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_skill(skill_id: int):
    skill = skills_service.get_skill_by_id(skill_id)
    if not skill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Skill not found.")
    skills_service.delete_skill(skill_id)