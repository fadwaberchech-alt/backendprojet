from pydantic import BaseModel

class CreateStudent(BaseModel):
    name: str
    email: str


class StudentResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True   # très important

class StudentUpdate(BaseModel):
    name: str
    email: str

    class Config:
        from_attributes = True   # très important

