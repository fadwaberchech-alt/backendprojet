from sqlalchemy import Column, Integer, String
from controler import Base


class Prof(Base):
    __tablename__ = "profs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    speciality = Column(String(100), nullable=False)
    
    
    
    
    