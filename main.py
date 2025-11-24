from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from ai_agent import get_agent_manager
import os
import database

app = FastAPI()

# Ensure DB is initialized
database.init_db()

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    response: str

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        agent_manager = get_agent_manager()
        
        # Special handling for initial greeting if message is empty or specific trigger
        # But the agent logic handles "Start conversation" if we pass a generic prompt like "Hello" or "Start".
        # However, the user wants the AGENT to start.
        # So if the message is "START_CONVERSATION_TRIGGER", we pass a hidden prompt to the agent to make it greet.
        
        input_msg = request.message
        if input_msg == "START_CONVERSATION_TRIGGER":
            input_msg = "Please check my appointment and propose the earlier slot as per your instructions."
            
        response_text = agent_manager.process_message(request.session_id, input_msg)
        return ChatResponse(response=response_text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
