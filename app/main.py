from fastapi import FastAPI
from app.routes.students import router as student_router
from app.routes.skills import router as skill_router
from app.routes.analytics import router as analytics_router


app = FastAPI(
    title = "My Student Skill Tracking Application",
    description = "This application allows students to track their skills and progress in various subjects.",
    version = "1.0.0",
) 

app.include_router(student_router, prefix="/students")
app.include_router(skill_router, prefix="/skills")
app.include_router(analytics_router, prefix="/analytics")