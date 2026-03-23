from fastapi import FastAPI, Depends, HTTPException, status

from sqlalchemy.orm import Session 
from schema import CourResponse,CreateCour,CourUpdate


from controler import engine, Base, SessionLocal #connexion
from model import Cour

app = FastAPI()

Base.metadata.create_all(bind=engine)#creer base de donne

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()