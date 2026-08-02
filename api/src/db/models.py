from sqlmodel import SQLModel,Field,Column
import uuid
from datetime import datetime,timezone
from sqlalchemy.dialects import postgresql as pg
from sqlalchemy import func
from typing import Optional



class User(SQLModel,table=True):
    __tablename__="users"
    uid:uuid.UUID =Field(
        sa_column=Column(
            pg.UUID,
            nullable=False,
            primary_key=True,
            server_default= func.gen_random_uuid()

        )

    )
    username: str
    email: str = Field(unique=True,nullable=False)
    password: str =Field(exclude=True)
    created_at: datetime = Field(
        default_factory= lambda: datetime.now(timezone.utc),
        sa_column= Column(
            pg.TIMESTAMP(timezone=True),
            nullable=False,
            server_default=func.now()
        )
    )
    updated_at: datetime = Field(
        default_factory= lambda: datetime.now(timezone.utc),
        sa_column=Column(
            pg.TIMESTAMP(timezone=True),
            nullable=False,
            server_default=func.now(),
            onupdate=func.now()
        )
    )
    deleted_at: Optional[datetime] = Field(
        default=None,
        sa_column=Column(
            pg.TIMESTAMP(timezone=True),
            nullable=True,
               
        )
    )

    def __repr__(self):
        return f"<User {self.username}>"

