from pydantic import BaseModel

class Student(BaseModel):
    name: str

new_student = {
    "name": "Parth"
}

student = Student(**new_student)

print(student.name)