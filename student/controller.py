
from fastapi import FastAPI, Depends, HTTPException, status, APIRouter
from sqlalchemy.orm import Session 
from .model import Student
from .schema import StudentResponse,CreateStudent,StudentUpdate
from database import engine, Base, SessionLocal 
router = APIRouter(prefix="/students", tags=["students"])

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/create_student")
def CreateStudent(student:CreateStudent, db: Session = Depends(get_db)):
    student = Student(name=student.name,email=student.email)
    db.add(student)
    db.commit()
    db.refresh(student)
    return student

@router.get("/studentList")
def get_users(db: Session = Depends(get_db)):
    return db.query(Student).all()# query talab w all lkol


@router.patch("/Students/{Student_id}", response_model=StudentResponse)
def update_Student(Student_id: int, student_update:StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == Student_id).first()
    if not student:
         raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    for key, value in student_update.dict(exclude_unset=True).items():
              setattr(student, key, value)
          
    db.commit()
    db.refresh(student)
    return student

@router.delete("/Students/{Student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_Student(Student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == Student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")

    db.delete(student)
    db.commit()
