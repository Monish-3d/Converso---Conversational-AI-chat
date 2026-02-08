from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from langchain_core.messages import HumanMessage
from graph import graph

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    message: str
    session_id: str = "default"

@app.post("/chat")
async def chat(msg: Message):
    config = {"configurable": {"thread_id": msg.session_id}}
    
    input_messages = [HumanMessage(content=msg.message)]
    result = graph.invoke({"messages": input_messages}, config)
    
    ai_response = result["messages"][-1].content
    
    return {"response": ai_response}

@app.get("/history/{session_id}")
async def get_history(session_id: str):
    config = {"configurable": {"thread_id": session_id}}
    state = graph.get_state(config)
    
    messages = []
    for msg in state.values.get("messages", []):
        messages.append({
            "role": "user" if msg.type == "human" else "assistant",
            "content": msg.content
        })
    
    return {"messages": messages}
