
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

from database import load_projects, get_all_projects
from recommender import recommend_projects

app = FastAPI(
    title="Skill Project Recommendation Platform"
)

class Student(BaseModel):
    name: str
    skills: List[str]
    interests: List[str]
    difficulty: str

@app.on_event("startup")
def startup():
    load_projects()

@app.get("/")
def home():
    return {
        "message": "Welcome to Skill Project Recommendation Platform API"
    }

@app.post("/students")
def create_student(student: Student):

    projects_df = get_all_projects()

    recommendations = recommend_projects(
        skills=student.skills,
        interests=student.interests,
        level=student.difficulty,
        projects_df=projects_df
    )

    return {
        "message": "Recommendations generated successfully",
        "student_name": student.name,
        "recommendations": recommendations
    }