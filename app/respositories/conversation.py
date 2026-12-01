from uuid import uuid4
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import Conversation,Message

class ConversationRepository:
    
    @staticmethod
    async def create(
        db:AsyncSession,
        user_id:int,
        title:str
    ):
        conversation =Conversation(
            user_id=user_id,
            thread_id=str(uuid4()),
            title=title[:30],
        )
        db.add(conversation)
        await db.commit()
        await db.refresh(conversation)
        return conversation
    
    @staticmethod
    async def get_owned(
        db:AsyncSession,
        conversation_id:int,
        user_id:int
    ):
        result =await db.execute(
            select(Conversation).where(
                Conversation.id==conversation_id,
                Conversation.user_id==user_id
            )
        )
        return result.scalar_one_or_none()
    
    @staticmethod
    async def add_message(
        db:AsyncSession,
        conversation_id:int,
        role:str,
        content:str
    ):
        message =Message(
            role=role,
            content=content,
            conversation_id=conversation_id
        )
        db.add(message)
        await db.commit()
        # await db.refresh(message)
        return message
    
    @staticmethod
    async def get_messages(
        db:AsyncSession,
        conversation_id:int
    ):
        result =await db.execute(
            select(Message)
            .where(
                Message.conversation_id==conversation_id
            )
            .order_by(Message.id)
        )
        return result.scalars().all()

        