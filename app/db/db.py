from app.models.models import Student, Skill, Analytics

students: list[Student] = []
skills: list[Skill] = []     
analytics: list[Analytics] = []

_current_student_id = 0
_current_skill_id = 0
_current_analytics_id = 0

def get_next_student_id() -> int:
    global _current_student_id
    _current_student_id += 1
    return _current_student_id

def get_next_skill_id() -> int:
    global _current_skill_id
    _current_skill_id += 1
    return _current_skill_id

def get_next_analytics_id() -> int:
    global _current_analytics_id
    _current_analytics_id += 1
    return _current_analytics_id