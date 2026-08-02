
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException,status
from sqlmodel import select
import asyncio

from src.db.models import User
from .schema import SignUpSchema,LogInSchema
from .utils import generate_password_hash,verify_password

class AuthService:
    async def get_user_by_email(self,email:str,session:AsyncSession):
        statement = select(User).where(User.email == email )
        result = await session.exec(statement)
        user = result.first()
        return user


    async def create_user(self,user_data:SignUpSchema,session:AsyncSession):
        user_data_dict = user_data.model_dump()
        user_data_dict['password'] = await asyncio.to_thread(
            generate_password_hash, 
            user_data_dict['password']
        )
        new_user = User(**user_data_dict)

        try:
            session.add(new_user)
            await session.commit()

            await session.refresh(new_user)
            return new_user

        except IntegrityError as e:
            await session.rollback()

            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A user with email already exists"
            )

        except Exception as e:
            await session.rollback()

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error while creating user"
            )


    async def login_user(self,login_data:LogInSchema,session:AsyncSession):

        user = await self.get_user_by_email(login_data.email,session)


        user_login_exception = HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate":"Bearer"}
        )

        if user is None:
            raise user_login_exception

        is_password_correct = await asyncio.to_thread(
            verify_password,
            login_data.password,
            user.password
        )

        if is_password_correct is False:
            raise user_login_exception

        return user
        









        

    


        
