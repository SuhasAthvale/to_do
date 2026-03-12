from pydantic import BaseModel

class TodoCreate(BaseModel):
    name: str
    date: str
    status: str

class TodoResponse(BaseModel):
    id: int
    name: str
    date: str
    status: str

    class Config:
        orm_mode = True