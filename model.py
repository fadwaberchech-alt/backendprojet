from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)


class Cour(Base):
    __tablename__ = "cours"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(150), unique=True, nullable=False)
    nbr_heurs = Column(Integer, nullable=False)
    subject = Column(String(100), nullable=False)


class Prof(Base):
    __tablename__ = "profs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    speciality = Column(String(100), nullable=False)
