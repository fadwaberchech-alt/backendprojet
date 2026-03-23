from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session 
from schemas import StudentResponse,CreateStudent,StudentUpdate
from database import engine, Base, SessionLocal #connexion
from model import Student


app = FastAPI()

Base.metadata.create_all(bind=engine)#creer base de donne

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/create_student")
def CreateStudent(student:CreateStudent, db: Session = Depends(get_db)):
    student = Student(name=student.name,email=student.email)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@app.get("/studentList")
def get_users(db: Session = Depends(get_db)):
    return db.query(Student).all()# query talab w all lkol

@app.get("/users/{user_id}", response_model=StudentResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Student).filter(Student.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="student non trouvé")
    return user

@app.patch("/Students/{Student_id}", response_model=StudentUpdate)
def update_Student(Student_id: int, student_update:StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == Student_id).first()
    if not Student:
         raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    for key, value in student_update.dict(exclude_unset=True).items():
              setattr(student, key, value)
          
    db.commit()
    db.refresh(student)
    return student

@app.delete("/Students/{Student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_Student(Student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == Student_id).first()
    if not Student:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")

    db.delete(student)
    db.commit()
