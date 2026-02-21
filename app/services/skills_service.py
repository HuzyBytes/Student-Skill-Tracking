from app.models.models import Skill
from app.db.db import skills, get_next_skill_id

def create_skill(name:str) -> Skill:
    skill = Skill(
        id = get_next_skill_id(),
        name = name
    )
    skills.append(skill)
    return skill

def get_all_skills() -> list[Skill]:
    return skills

def get_skill_by_id(skill_id: int) -> Skill | None:
    return next((s for s in skills if s.id == skill_id), None)
    
def update_skill(skill: Skill, name: str | None) -> Skill:
    if name is not None:
        skill.name = name
    return skill

def delete_skill(skill: Skill) -> None:
    skills.remove(skill)

