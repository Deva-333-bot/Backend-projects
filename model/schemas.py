
# schemas.py
from pydantic import BaseModel

# Request model for registration
class UserCreate(BaseModel):
    username: str
    password: str

# Response model for token
class Token(BaseModel):
    access_token: str
    token_type: str

# User response model
class UserResponse(BaseModel):
    id: int
    username: str

    class Config:
        orm_mode = True
