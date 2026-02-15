from pydantic import BaseModel

class CaseCreate(BaseModel):
    name: str
    description: str
    
class CaseResponse(CaseCreate):
    id: int
    
    class Config:
        orm_mode = True