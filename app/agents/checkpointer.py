from langgraph.checkpoint.mysql.aio import AIOMySQLSaver
from app.core.config import settings

async def create_checkpointer():
    checkpointer =AIOMySQLSaver.from_conn_string(
        settings.checkpoint_database_url
    )
    return checkpointer