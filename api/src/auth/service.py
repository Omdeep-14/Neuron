from .schema import SignUpSchema
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.models import User

class UserService:
    async def create_user(self,user_data:SignUpSchema,session:AsyncSession):
        user_data_dict = user_data.model_dump()
        new_user = User(**user_data_dict)
        pass
