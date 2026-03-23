from pydantic import BaseModel

class CreateProf(BaseModel):
    name: str
    email: str
    speciality:str

class ProfResponse(BaseModel):
    id: int
    name: str
    email: str
    speciality:str


    class Config:
        from_attributes = True   # très important