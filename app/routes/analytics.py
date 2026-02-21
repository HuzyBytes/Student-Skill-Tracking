from fastapi import APIRouter, HTTPException, status
from app.schemas.schemas import AnalyticsCreate, AnalyticsResponse, AnalyticsUpdate
from app.services import analytics_service

router = APIRouter(tags=["Analytics"])

@router.post("/analytics", response_model=AnalyticsResponse, status_code=status.HTTP_201_CREATED)
def create_analytics(analytics: AnalyticsCreate):
    if analytics.proficiency < 1 or analytics.proficiency > 5:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Proficiency must be between 1 and 5.")
    if analytics.assesment_score < 0 or analytics.assesment_score > 100:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Assessment score must be between 0 and 100.")
    return analytics_service.create_analytics(analytics)

@router.get("/analytics/{analytics_id}", response_model=AnalyticsResponse)
def get_analytics_by_id(analytics_id: int):
    analytics = analytics_service.get_analytics_by_id(analytics_id)
    if not analytics:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analytics record not found.")
    return analytics

@router.get("/analytics", response_model=list[AnalyticsResponse])
def get_all_analytics():
    return analytics_service.get_all_analytics()

@router.put("/analytics/{analytics_id}", response_model=AnalyticsResponse) 
def update_analytics(analytics_id: int, analytics_update: AnalyticsUpdate):
    analytics = analytics_service.get_analytics_by_id(analytics_id)
    if not analytics:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analytics record not found.")
    return analytics_service.update_analytics(analytics, analytics_update.proficiency, analytics_update.assesment_score)

@router.delete("/analytics/{analytics_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_analytics(analytics_id: int):
    analytics = analytics_service.get_analytics_by_id(analytics_id)
    if not analytics:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Analytics record not found.")
    analytics_service.delete_analytics(analytics)

@router.get("/analytics/student/{student_id}/average_proficiency", response_model=float)
def get_student_average_proficiency(student_id: int):
    return analytics_service.get_average_proficiency_per_student(student_id)

@router.get("/analytics/top_students", response_model=list[AnalyticsResponse])
def get_top_students(limit: int = 3):
    return analytics_service.get_top_3_students_by_assesment_score()

@router.get("/analytics/most_popular_skills", response_model=list[AnalyticsResponse])
def get_most_popular_skills():
    return analytics_service.get_most_popular_skill()

