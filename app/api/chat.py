
from fastapi import APIRouter,Depends,Request,HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.schemas.chat import ChatRequest,ChatResponse
from app.services.chat import ChatService,ConversationNotFoundError
from app.core.dependencies import get_current_user
chat_router =APIRouter(
    prefix="/api",
    tags=["Agent Chat"]
)
@chat_router.post(
    "/chat",
    response_model=ChatResponse
)
async def chat(
    payload:ChatRequest,
    requset:Request,
    db:AsyncSession =Depends(get_db),
    current_user=Depends(get_current_user)
):
    service = ChatService(requset.app.state.graph)
    try:
        result =await service.chat(
            db=db,
            user_id=current_user.id,
            message=payload.message,
            conversation_id=payload.conversation_id
        )
        return result
    except ConversationNotFoundError as exc:
        raise HTTPException(
            status_code=404,
            detail=str(exc)
        ) from exc
