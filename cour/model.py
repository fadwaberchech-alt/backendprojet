from sqlalchemy import Column, Integer, String
from controller import Base

class Cour(Base):
    __tablename__ = "cours"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(150), unique=True, nullable=False)
    nbr_heurs = Column(Integer, nullable=False)
    subject = Column(String(100), nullable=False)