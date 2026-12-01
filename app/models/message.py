from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,DateTime,func,ForeignKey,Text
from datetime import datetime

class Message(Base):
    __tablename__="messages"
    id:Mapped[int]=mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    conversation_id:Mapped[int]=mapped_column(
        ForeignKey("conversations.id"),
        nullable=False,
        index=True
    )
    role:Mapped[str]=mapped_column(
        String(20),
        nullable=False
    )   
    content:Mapped[str]=mapped_column(
        Text,
        nullable=False
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),        
    )
    conversation:Mapped["Conversation"]=relationship(
        back_populates="messages",        
    )
