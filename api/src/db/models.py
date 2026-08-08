from sqlmodel import SQLModel,Field,Column
import uuid
from datetime import datetime,timezone
from sqlalchemy.dialects import postgresql as pg
from sqlalchemy import func
from typing import Optional,Dict,Any
from sqlalchemy import Index,String,Integer,TEXT
from enum import Enum



#-------------------User profile data models------------------------------------------

class User(SQLModel,table=True):
    __tablename__="users"
    uid:uuid.UUID =Field(
        sa_column=Column(
            pg.UUID(as_uuid=True),
            nullable=False,
            primary_key=True,
            server_default= func.gen_random_uuid()

        )

    )
    username: str
    email: str = Field(unique=True,nullable=False)
    password_hash: str =Field(exclude=True)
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

#-----------------Block Data Models------------------------------------------------

class BlockType(str, Enum):
    PAGE = "page"
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    TODO = "todo"
    IMAGE = "image"
    CODE = "code"

class Block(SQLModel,table=True):
    __tablename__="blocks"
    id:uuid.UUID = Field(
        sa_column=Column(
            pg.UUID(as_uuid=True),
            primary_key=True,
            nullable=False,
            server_default=func.gen_random_uuid()
        )
    )
    __table_args__ = (
        Index(
            "ix_blocks_parent_position",
            "workspace_id",
            "parent_id",
            "position",
        ),
    )   
    parent_id:Optional[uuid.UUID] = Field(
        default=None,
        foreign_key="blocks.id",
        
        
    )
    owner_id:uuid.UUID = Field(
        foreign_key="users.uid",
        index=True,
        sa_type=pg.UUID(as_uuid=True)

    )
    type:BlockType =Field(
        sa_column=Column(
            String(20),
            nullable=False
        )
    )
    position:str =Field(
        sa_column=Column(
            TEXT    ,
            nullable=False
        )
    )
    workspace_id: uuid.UUID = Field(foreign_key="workspaces.id", index=True)
    version: int = Field(default=1, sa_column=Column(Integer, nullable=False, server_default="1"))
    created_at:datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(
            pg.TIMESTAMP(timezone=True),
            server_default=func.now(),
            nullable=False,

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
            nullable=True
        )
    )
    def __repr__(self):
        return f"<Block {self.type} {self.id}>"

class BlockData(SQLModel,table=True):
    __tablename__= "block_data"

    block_id: uuid.UUID=Field(
        foreign_key="blocks.id",
        sa_type=pg.UUID(as_uuid=True),
        primary_key=True   
    )
    properties: Dict[str,Any]=Field(
        default_factory=dict,
        sa_type=pg.JSONB
    )

class WorkSpace(SQLModel,table=True):
    __tablename__="workspaces"
    id:uuid.UUID = Field(
        sa_column=Column(
            pg.UUID(as_uuid=True),
            nullable=False,
            primary_key=True,
            server_default=func.gen_random_uuid()


        )
    )
    owner_id:uuid.UUID =Field(
        sa_type=pg.UUID(as_uuid=True),
        foreign_key="users.uid",
        index=True

    )
    name:str
    created_at:datetime =Field(
        default_factory= lambda : datetime.now(timezone.utc),
        sa_column=Column(
            pg.TIMESTAMP(timezone=True),
            server_default=func.now(),
            nullable=False,

        )
    )
    deleted_at: Optional[datetime] = Field(
        default=None,
        sa_column=Column(
            pg.TIMESTAMP(timezone=True),
            nullable=True
        )
    )
    

    





