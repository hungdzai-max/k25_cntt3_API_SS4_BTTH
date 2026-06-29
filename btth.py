from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

class Course(BaseModel):
    id: int
    name: str
    category: str
    price: int
    mode: str

class CourseResponse(BaseModel):
    message: str
    data: List[Course]

@app.get("/courses", response_model=CourseResponse)
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search", response_model=CourseResponse)
def search_courses(
    mode: Optional[str] = Query(None),
    category: Optional[str] = Query(None)
):
    filtered_courses = courses
    if mode:
        filtered_courses = [c for c in filtered_courses if c["mode"] == mode]
    if category:
        filtered_courses = [c for c in filtered_courses if c["category"] == category]
        
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": filtered_courses
    }

@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    return {
        "message": "Không tìm thấy khóa học"
    }
