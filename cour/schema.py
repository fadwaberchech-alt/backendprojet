from pydantic import BaseModel

class CreateCour(BaseModel):
    title: str
    description: str
    nbr_heurs:int
    subject:str


class CourResponse(BaseModel):
    id: int
    title: str
    description: str
    nbr_heurs:int
    subject:str

    class Config:
        from_attributes = True  

class CourUpdate(BaseModel):
    title: str
    description: str
    nbr_heurs:int
    subject:str

    class Config:
        from_attributes = True  

