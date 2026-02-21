from app.models.models import Analytics
from app.db.db import analytics, get_next_analytics_id

def create_analytics(student_id: int, skill_id: int, proficiency: int, assesment_score: int) -> Analytics:
    analytics_entry = Analytics(
        id= get_next_analytics_id(),
        student_id = student_id,
        skill_id = skill_id,
        proficiency = proficiency,
        assesment_score = assesment_score
    )
    analytics.append(analytics_entry)   
    return analytics_entry

def get_all_analytics() -> list[Analytics]:
    return analytics

def get_analytics_by_id(analytics_id: int) -> Analytics | None:
    return next((a for a in analytics if a.id == analytics_id), None)
    
def update_analytics(analytics_entry: Analytics, proficiency: int | None, assesment_score: int | None) -> Analytics:
    if proficiency is not None:
        analytics_entry.proficiency = proficiency
    if assesment_score is not None:
        analytics_entry.assesment_score = assesment_score
    return analytics_entry

def delete_analytics(analytics_entry: Analytics) -> None:
    analytics.remove(analytics_entry)

def get_average_proficiency_per_student(student_id: int) -> float:
    student_analytics = [a for a in analytics if a.student_id == student_id]
    if not student_analytics:
        return 0.0
    total_proficiency = sum(a.proficiency for a in student_analytics)
    return total_proficiency / len(student_analytics)

def get_top_3_students_by_assesment_score() -> list[Analytics]:
    sorted_analytics = sorted(analytics, key=lambda a: a.assesment_score, reverse=True)
    return sorted_analytics[:3]

def get_most_popular_skill() -> int | None:
    if not analytics:
        return None
    skill_counts = {}
    for a in analytics:
        skill_counts[a.skill_id] = skill_counts.get(a.skill_id, 0) + 1
    most_popular_skill_id = max(skill_counts, key=skill_counts.get)
    return most_popular_skill_id