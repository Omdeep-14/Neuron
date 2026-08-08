

from sqlalchemy.ext.asyncio.session import AsyncSession
from sqlalchemy import select
from uuid import UUID

from .schema import PageCreate,ParagraphCreate,TodoCreate,ImageCreate
from src.db.models import WorkSpace,Block,BlockType,BlockData

class CreateService:
    async def create_page(self,user_id:UUID,page_data:PageCreate,session:AsyncSession):
        workspace = await session.scalar(
            select(WorkSpace).where(
                WorkSpace.id == page_data.workspace_id,
                WorkSpace.owner_id == user_id,
                WorkSpace.deleted_at.is_(None) 
            )
        )

        if workspace is None:
            raise ValueError("Workspace not found")

        if page_data.parent_id is not None:
            parent = await session.scalar(
                select(Block).where(
                    Block.id == page_data.parent_id,
                    Block.workspace_id == page_data.workspace_id,
                    Block.owner_id == user_id,
                    Block.deleted_at.is_(None),
                    Block.type == BlockType.PAGE,

                )
            )

            if parent is None:
                raise ValueError("Parent page not found")


        block = Block(
            parent_id=page_data.parent_id,
            owner_id= user_id,
            type = BlockType.PAGE,
            workspace_id=page_data.workspace_id,
            position=page_data.position

        )

        session.add(block)

        await session.flush()

        block_data =BlockData(
            block_id=block.id,
            properties={
                "title":page_data.title
            },
        )

        session.add(block_data)

        await session.commit()

        return block

    async def create_paragraph(self,user_id:UUID,para_data:ParagraphCreate,session:AsyncSession):

        workspace = await session.scalar(
            select(WorkSpace).where(
                WorkSpace.id == para_data.workspace_id,
                WorkSpace.owner_id == user_id,
                WorkSpace.deleted_at.is_(None)
            )

        )

        if workspace is None:
            raise ValueError("Workspace not found")

        if para_data.parent_id is not None:
            parent = await session.scalar(
                select(Block).where(
                    Block.id  == para_data.parent_id,
                    Block.owner_id == user_id,
                    Block.type == BlockType.PAGE,
                    Block.workspace_id == para_data.workspace_id,
                    Block.deleted_at.is_(None)
                )
            )

            if parent is None:
                raise ValueError("Parent not found")


        block = Block(
            parent_id= para_data.parent_id,
            owner_id=user_id,
            type = BlockType.PARAGRAPH,
            position=para_data.position,
            workspace_id=para_data.workspace_id
        )

        session.add(block)

        await session.flush()

        block_data = BlockData(
            block_id=block.id,
            properties={
                "text": para_data.text,
            },
        )

        session.add(block_data)

        await session.commit()

        return block

    async def create_todo(self,user_id:UUID,todo_data:TodoCreate,session:AsyncSession):

        workspace = await session.scalar(
            select(WorkSpace).where(
                WorkSpace.owner_id==user_id,
                WorkSpace.id ==todo_data.workspace_id,
                WorkSpace.deleted_at.is_(None)
            )
        )

        if workspace is None:
            raise ValueError("Workspace not found")

        if todo_data.parent_id is not None:
            parent = await session.scalar(
                select(Block).where(
                    Block.id == todo_data.parent_id,
                    Block.owner_id == user_id,
                    Block.type == BlockType.PAGE,
                    Block.workspace_id == todo_data.workspace_id,
                    Block.deleted_at.is_(None)
                )
            )

            if parent is None:
                raise ValueError("Parent not found")

        block = Block(
            parent_id=todo_data.parent_id,
            owner_id=user_id,
            type = BlockType.TODO,
            position= todo_data.position,
            workspace_id= todo_data.workspace_id,

        )

        session.add(block)

        await session.flush()

        block_data = BlockData(
            block_id= block.id,
            properties= {
                "text": todo_data.text,
                "checked" : todo_data.checked
            }
        )

        session.add(block_data)

        await session.commit()

        return block

    async def create_image(self,user_id:UUID,image_data:ImageCreate,session:AsyncSession):

        workspace = await session.scalar(
            select(WorkSpace).where(
                WorkSpace.id == image_data.workspace_id,
                WorkSpace.owner_id == user_id,
                WorkSpace.deleted_at.is_(None)
            )
        )

        if workspace is None:
            raise ValueError("Workspacce not found")

        if image_data.parent is not None:
            parent= await session.scalar(
                select(Block).where(
                    Block.id == image_data.parent_id,
                    Block.owner_id == user_id,
                    type == BlockType.PAGE,
                    Block.workspace_id == image_data.workspace_id,
                    Block.deleted_at.is_(None)
                )
            )

            if parent is None:
                raise ValueError("Parent not found")

        block = Block(
            parent_id=image_data.parent_id,
            owner_id=user_id,
            type = BlockType.IMAGE,
            position=image_data.position,
            workspace_id=image_data.workspace_id,

        )

        session.add(block)

        await session.flush()

        block_data =BlockData(
            block_id=block.id,
            properties={
                "url": image_data.url,
                "height": image_data.height,
                "width": image_data.width
            }
        )

        session.add(block_data)

        await session.commit()

        return block




