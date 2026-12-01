from langchain_openai import ChatOpenAI
from langgraph.graph import StateGraph,START,END,MessagesState
from app.core.config import settings

def build_graph(checkpointer):
    llm_kwargs ={
        "model":settings.deepseek_model,
        "api_key":settings.deepseek_api_key,
        "base_url":settings.deepseek_base_url,
        "timeout":30
    }
    llm =ChatOpenAI(**llm_kwargs)

    async def assistant(state:MessagesState):
        response =await llm.ainvoke(
            state["messages"]
        )
        return {
            "messages":[response]
        }
    
    builder =StateGraph(MessagesState)
    builder.add_node("assistant",assistant)
    builder.add_edge(START,"assistant")
    builder.add_edge("assistant",END)
    graph = builder.compile(checkpointer=checkpointer)
    return graph