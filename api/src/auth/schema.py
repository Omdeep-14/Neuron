from pydantic import BaseModel,Field,EmailStr,field_validator
from src.config import config
import re

PASSWORD_REGEX = config.PASSWORD_REGEX

class SignUpSchema(BaseModel):
    username:str = Field(min_length=2,max_length=20,examples=["abc12"])
    email:EmailStr = Field(examples=["abc@gmail.com"])
    password:str = Field(min_length=6,max_length=20,description="Password should have a letter,number,special character and length should be more than 6 and less than 20")

    @field_validator("password")
    @classmethod
    def validate_password(cls,value:str)->str:
        if not re.match(PASSWORD_REGEX,value):
            raise ValueError("Password should have a letter,number,special character and length should be more than 6 and less than 20")
        return value
