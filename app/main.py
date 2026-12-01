from fastapi import FastAPI
from contextlib import asynccontextmanager
from langgraph.checkpoint.mysql.asyncmy import AsyncMySaver
from app.database.session import engine
from app.core.config import settings
from app.agents.graph import build_graph
from app.api.compose import router


@asynccontextmanager
async def lifespan(app:FastAPI):
    try:
        async with AsyncMySaver.from_conn_string(
            settings.checkpoint_database_url
        ) as checkpointer:
            await checkpointer.setup()
            graph = build_graph(checkpointer=checkpointer)
            app.state.graph =graph
            yield
    finally:
        await engine.dispose()

app=FastAPI(
    title=settings.app_name,
    lifespan=lifespan
)
app.include_router(router=router)


@app.get("/health")
async def health():
    return {
        "status":"ok"
    }


