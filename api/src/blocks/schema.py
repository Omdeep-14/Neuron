from pydantic import BaseModel,ConfigDict,Field,HttpUrl
from typing import Dict,Any,Optional
from src.db.models import BlockType
from datetime import datetime
from uuid import UUID





#-----------------WorkSpace schema---------------

class WorkspaceCreate(BaseModel):
    name: str


class WorkspaceUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=255
    )


class WorkspaceResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    owner_id: UUID
    name: str
    created_at: datetime

#--------------Block type schema--------------
class PageCreate(BaseModel):
    parent_id: UUID | None = None
    workspace_id: UUID
    title: str =Field(min_length=1,max_length=255)
    position:str

class ParagraphCreate(BaseModel):
    workspace_id: UUID
    parent_id: UUID 
    position: str
    text: str

class HeadingCreate(BaseModel):
    workspace_id: UUID
    parent_id: UUID 
    position: str
    text: str
    level: int = Field(ge=1,le=6)

class TodoCreate(BaseModel):
    workspace_id: UUID
    parent_id: UUID 
    position: str
    text: str
    checked: bool = False

class ImageCreate(BaseModel):
    workspace_id : UUID
    position:str
    parent_id: UUID
    url: HttpUrl
    width: int
    height: int



#--------------------Individual block validation-----------
class PageProperties(BaseModel):
    title: str =Field(min_length=1,max_length=255)

class ParagraphProperties(BaseModel):
    text: str

class TodoProperties(BaseModel):
    text: str
    checked: bool = False

class HeadingProperties(BaseModel):
    text: str
    level: int = Field(ge=1,le=6)

class ImageProperties(BaseModel):
    url: HttpUrl
    width: int = Field(gt=0)
    height: int =Field(gt=0)

#---------------Block update Schema------------

class UpdatePage(BaseModel):
    title: str | None = Field(min_length=1,max_length=255,default=None)
    position: str | None = None

class UpdateParagraph(BaseModel):
    text: str | None = None
    position: str | None = None

class UpdateTodo(BaseModel):
    text:str | None = None
    checked: bool | None = None
    position: str | None = None

class UpdateHeading(BaseModel):
    text: str | None = None
    level: int | None = Field(ge=1,le=6,default=None)
    position:str | None = None


class UpdateImage(BaseModel):
    url : HttpUrl | None = None
    width:int | None = Field(gt=0,default=None)
    height: int | None = Field(gt=0,default=None)
    position: str | None =None


#-----------------Enum for properties---------------
BlockProperties = (
    PageProperties
    | ParagraphProperties
    | TodoProperties
    | HeadingProperties
    | ImageProperties
)

#--------------Block schema----------------------
#-------------Block Schema--------------




class BlockResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    parent_id:UUID | None = None
    workspace_id: UUID
    type: BlockType
    position: str
    version: int
    properties: BlockProperties

class BlockMove(BaseModel):
    parent_id: UUID | None
    position: str