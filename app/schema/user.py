from pydantic import BaseModel, ConfigDict

class CreateUser(BaseModel):
    name: str
    email: str
    

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    
    model_config = ConfigDict(from_attributes= True)