from fastapi import FastAPI 
from pydantic import BaseModel
from typing import List
app=FastAPI()

class Cour(BaseModel):
    id:int
    title:str
    description:str
    nbr_heurs:int
    subject:str
class Student(BaseModel):
    id:int
    first_name:str
    last_name:str
    date_birth:str
    adresse:str
    email:str
    classe:str

students:List[Student]=[
{
    "id": 1,
    "first_name": "Ali",
    "last_name": "Ben Salah",
    "date_birth": "2003-05-12",
    "adresse": "Tunis",
    "email": "ali@gmail.com",
    "classe": "L2DSI"
  },
  {
    "id": 2,
    "first_name": "Sara",
    "last_name": "Trabelsi",
    "date_birth": "2002-11-20",
    "adresse": "Sfax",
    "email": "sara@gmail.com",
    "classe": "L2DSI"
  },
  {
    "id": 3,
    "first_name": "Fadwa",
    "last_name": "berchech",
    "date_birth": "2003-02-08",
    "adresse": "Mednine",
    "email": "fadwa@gmail.com",
    "classe": "L2DSI"
  }
]
cours:List[Cour]=[
     {
    "id": 1,
    "title": "Programmation Python",
    "description": "Introduction à Python et bases de la programmation",
    "nbr_heurs": 30,
    "subject": "Informatique"
  },
  {
    "id": 2,
    "title": "Base de données",
    "description": "Modélisation et SQL",
    "nbr_heurs": 25,
    "subject": "Informatique"
  },
  {
    "id": 3,
    "title": "Mathématiques",
    "description": "Statistiques et probabilités",
    "nbr_heurs": 20,
    "subject": "Math"
  }

]
@app.post("/student_create")
def createStudent (StudentPost:Student):
    students.append(new_student)
    return(" student",students)

@app.post("/cour_create")
def createStudent (new_cour:Cour):
    cours.append(new_cour)
    return(" cour",cours)

@app.get("/cours/{id}")
def getCourById(id:int):
  for cour in cours:
    if cour["id"]==id:
      return cour
      


@app.post("/cour_create")
def createCour (courPost:Cour):
    students.append(courPost)

@app.get("/students")
def getStudents():
    return students
@app.get("/students/{id}")
def getStudentById(id:int):
  for student in students:
    if student["id"]==id:
      return student

@app.get("/studentsclasse/{classe}")
def getStudentsByClasse(classe: str):
    result = []
    for student in students:
        if student["classe"] == classe:
            result.append(student)
    return ("first_name:",student["first_name"])
@app.delete("/cours/{id}")
def deleteCour(id: int):
    for i, cour in enumerate(cours):
        if cour["id"] == id:
            deleted_cour = cours.pop(i)
            return {
                "message": "cours supprimé",
                "cour": deleted_cour
            }
    return {"error": "cours non trouvé"}
