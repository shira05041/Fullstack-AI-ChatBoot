import os
from fastapi import FastAPI, APIRouter, WebSocket, Request, BackgroundTasks, HTTPException, WebSocketDisconnect, Depends
import uuid
from redis.commands.json.path import Path
from src.schema.chat import Chat
from src.socket.connection import ConnectionManager
from src.socket.utils import get_token
from src.redis.producer import Producer
from src.redis.config import Redis

chat = APIRouter()
manager = ConnectionManager()
redis = Redis()


# @route   POST /token
# @desc    Route to generate chat token
# @access  Public

@chat.post("/token")
async def token_generator(name: str, request: Request):
    token = str(uuid.uuid4())

    if name == "":
        raise HTTPException(status_code=400, detail={
            "loc": "name", "msg": "Enter a valid name"})
    
    json_client = await redis.create_json_connection()

    chat_session = Chat(
        token=token,
        messages=[],
        name=name
    )

    json_client.set(str(token), Path.root_path(), chat_session.model_dump())

    redis_client = await redis.create_connection()
    await redis_client.expire(str(token),3600)
    
    return chat_session.model_dump()


# @route   POST /refresh_token
# @desc    Route to refresh token
# @access  Public

@chat.get("/refresh_token")
async def refresh_token(request: Request, token: str):
    return None

# @route   Websocket /chat
# @desc    Socket for chatbot
# @access  Public

@chat.websocket("/chat")
async def websocket_endpoint(websocket: WebSocket, token: str = Depends(get_token)):
    await manager.connect(websocket)
    redis_client = await redis.create_connection()
    producer = Producer(redis_client)

    try:
        while True:
            data = await websocket.receive_text()
            print(data)
            stream_data = {}
            stream_data[str(token)] = str(data)
            await producer.add_to_stream(stream_data, "message_channel")
            await manager.send_personal_message(f"Response: Simulating response from the GPT service", websocket)

    except WebSocketDisconnect:
        manager.disconnect(websocket)

    return None    