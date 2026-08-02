from pydantic import BaseModel,Field,EmailStr,field_validator
from src.config import config
import re



class SignUpSchema(BaseModel):
    username:str = Field(min_length=2,max_length=20,examples=["abc12"])
    email:EmailStr = Field(examples=["abc@gmail.com"])
    password:str = Field(min_length=6,max_length=20,description="Password should have a letter,number,special character and length should be more than 6 and less than 20")

    @field_validator("password")
    @classmethod
    def validate_password(cls,value:str)->str:
        if not any(char.isalpha() for char in value):
            raise ValueError("Password must contain at least one letter.")
            
        
        if not any(char.isdigit() for char in value):
            raise ValueError("Password must contain at least one number.")
            
       
        special_chars = "@$!%*#?&"
        if not any(char in special_chars for char in value):
            raise ValueError(f"Password must contain at least one special character from: {special_chars}")
        return value

class LogInSchema(BaseModel):
    email:EmailStr = Field(examples=["abc@gmail.com"])
    password:str = Field(min_length=6,max_length=20)

class UserReponseSchema(BaseModel):
    email:EmailStr=Field(examples=["abc@gmail.com"])
    username:str = Field(min_length=2,max_length=20,examples=["abc12"])