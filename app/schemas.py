from enum import Enum
from pydantic import BaseModel, ConfigDict, Field, EmailStr
from pydantic import model_validator

class Usercreate(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)


class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)


class TaskStatus(str, Enum):
    Pending = "Pending"
    In_Progress = "In_Progress"
    Completed = "Completed"


class TaskCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10, max_length=500)
    status: TaskStatus = Field(default=TaskStatus.Pending)
    
        
class TaskResponse(BaseModel):
    user_id: int
    id: int
    title: str
    description: str
    status: TaskStatus

    model_config = ConfigDict(from_attributes=True)
    
    
class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None
    password: str | None = Field(default=None, min_length=8, max_length=100)
    
    @model_validator(mode="after")
    def check_not_null(self):
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")
        return self
    

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=10, max_length=500)
    status: TaskStatus | None = None
    
    @model_validator(mode="after")
    def check_not_null(self):
        for field_name in self.model_fields_set:
            if getattr(self, field_name) is None:
                raise ValueError(f"{field_name} cannot be null")
        return self


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=100)



