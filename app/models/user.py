from app.database.base import Base
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import Integer,String,DateTime,func,ForeignKey,Boolean
from datetime import datetime
class User(Base):
    __tablename__="users"
    id:Mapped[int]=mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
    )
    username:Mapped[str]=mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )
    email:Mapped[str]=mapped_column(
        String(100),
        unique=True,
        nullable=False
    )
    hashed_password:Mapped[str]=mapped_column(
        String(255),
        nullable=False,        
    )
    is_active:Mapped[bool]=mapped_column(
        Boolean,
        nullable=False,
        default=True
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    conversations:Mapped[list["Conversation"]]=relationship(
        back_populates="user",
        cascade="all,delete-orphan"
    )

