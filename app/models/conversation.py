from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,DateTime,func,ForeignKey
from datetime import datetime

class Conversation(Base):
    __tablename__="conversations"
    id:Mapped[int]=mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    user_id:Mapped[int]=mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )
    thread_id:Mapped[str]=mapped_column(
        String(100),
        unique=True,
        nullable=False
    )
    title:Mapped[str]=mapped_column(
        String(200),
        default="新建对话"
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),        
    )
    user:Mapped["User"]=relationship(
        back_populates="conversations",        
    )
    messages:Mapped[list["Message"]]=relationship(
        back_populates="conversation",
        cascade="all,delete-orphan"
    )
