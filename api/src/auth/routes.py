from fastapi import APIRouter,status,Depends
from sqlalchemy.ext.asyncio.session import AsyncSession

from .schema import SignUpSchema,UserReponseSchema,LogInSchema
from .service import AuthService
from src.db.main import get_session

auth_router = APIRouter()
auth_service = AuthService()

@auth_router.post('/signup',response_model=UserReponseSchema,status_code=status.HTTP_201_CREATED)
async def signup_endpoint(user_data:SignUpSchema,session:AsyncSession=Depends(get_session)):
    new_user = await auth_service.create_user(user_data,session)
    return new_user

@auth_router.post('/login',status_code=status.HTTP_200_OK)
async def login_endpoint(user_data:LogInSchema,session:AsyncSession=Depends(get_session)):
    user = await auth_service.login_user(user_data,session)

    return {
        "message":"User login successful",
        "email":user.email
    }