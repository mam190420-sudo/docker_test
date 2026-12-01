from langchain_core.messages import HumanMessage
from sqlalchemy.ext.asyncio import AsyncSession
from app.respositories.conversation import ConversationRepository

class ConversationNotFoundError(LookupError):
    pass

class ChatService:
    def __init__(self,graph):
        self.graph =graph
    
    async def chat(
        self,
        db:AsyncSession,
        user_id:int,
        message:str,
        conversation_id:int | None=None
    ):
        # 获取或创建会话
        if conversation_id is None:
            conversation = await ConversationRepository.create(
                db=db,
                user_id=user_id,
                title=message
            )
        else:
            conversation= await ConversationRepository.get_owned(
                db=db,
                conversation_id=conversation_id,
                user_id=user_id
            )
            if conversation is None:
                raise ConversationNotFoundError("会话不存在或者无权访问")
        # 保存用户消息
        await ConversationRepository.add_message(
            db=db,
            conversation_id=conversation.id,
            role="user",
            content=message
        ) 
        thread_id= conversation.thread_id
        config={
            "configurable":{
                "thread_id":thread_id
            }
        }
        result =await self.graph.ainvoke(
            {
                "messages":[HumanMessage(content=message)]
            },
            config=config
        )
        answer= result["messages"][-1].content
        if not isinstance(answer,str):
            answer=str(answer)
        await ConversationRepository.add_message(
            db=db,
            conversation_id=conversation.id,
            role="assistant",
            content=answer
        ) 
        return {
            "conversation_id":conversation.id,
            "answer":answer
        }      