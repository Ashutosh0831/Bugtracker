from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserCreate(BaseModel):
    email : EmailStr
    password : str = Field(min_length = 8 , max_length = 64)
    full_name : str | None = None


class UserLogin(BaseModel):
    email: EmailStr
    password : str = Field(min_length= 8, max_length = 64)



class UserOut(BaseModel):
    id : int
    email: EmailStr
    full_name : str | None = None

    class UserResponse(BaseModel):
        model_config = ConfigDict(from_attributes=True)