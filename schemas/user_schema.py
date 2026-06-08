from pydantic import BaseModel

class CreateUserSchema(BaseModel):
    name: str
    email:str
class UserResponseSchema(BaseModel):
    id: int
    name: str
    email:str
    
    class Config:
        from_attributes=True