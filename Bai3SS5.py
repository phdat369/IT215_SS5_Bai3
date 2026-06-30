from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]
app = FastAPI()
@app.get("/registrations")
def get_registrations():
    return {"message":"Danh sách đăng ký",
            "data": registrations}
class CreateStudent(BaseModel):
    student_id: int 
    course_id: int 
@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registrations(student: CreateStudent):
    id_input  = next((user for user in students if user["id"] == student.student_id), None)
    course_input  = next((course for course in courses if course["id"] == student.course_id), None)
    quantity = 0
    if id_input and course_input: 
        check_registrations = next((register for register in registrations if register["student_id"] == id_input["id"] and register["course_id"] == course_input["id"]),None)
        if check_registrations:
            raise HTTPException(
                status_code=409,
                detail="Student already registered this course"
            )
        for register in registrations:
            if register["course_id"] == course_input["id"]:
                quantity += 1
        for course in courses:
            if course["id"] == course_input["id"]:
                if course["capacity"] ==  quantity:
                    raise HTTPException(
                        status_code=409,
                        detail="Course is full"
                    )
        new_id = max((register["id"] for register in registrations),default=0)+1
        registrations.append({
            "id": new_id,
            **student.dict()
            })
        return {
            "message": "Registration successful"
        }
    if not id_input:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    if not course_input:
        raise HTTPException(
            status_code=404,
            detail="Course not found"
        )
