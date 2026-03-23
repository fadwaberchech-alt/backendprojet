from fastapi import FastAPI, Depends, HTTPException, status

from sqlalchemy.orm import Session 
from schema import ProfResponse,CreateProf,ProfUpdate


from controler import engine, Base, SessionLocal #connexion
from model import Prof

app = FastAPI()

Base.metadata.create_all(bind=engine)#creer base de donne

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
@app.get("/profList")
def get_users(db: Session = Depends(get_db)):
    return db.query(Prof).all()# query talab w all lkol

@app.get("/prof/{prof_id}", response_model=ProfResponse)
def get_user(prof_id: int, db: Session = Depends(get_db)):
    prof = db.query(Prof).filter(prof.id == prof_id).first()
    if not prof:
        raise HTTPException(status_code=404, detail="prof non trouvé")
    return prof

@app.post("/create_prof")
def CreateProf(prof:CreateProf, db: Session = Depends(get_db)):
    prof = Prof(name=prof.name,email=prof.email,speciality=prof.speciality)
    db.add(prof)
    db.commit()
    db.refresh(prof)
    return prof