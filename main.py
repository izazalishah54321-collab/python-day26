import json
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from connection_manager import manager

app = FastAPI(title="WebSocket Engine")

# Just a simple health check route so we know the server is running
@app.get("/")
async def root():
    return {"message": "WebSocket server is up and running!"}

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    # 1. Handle the handshake and connect
    await manager.connect(websocket)
    
    # Let everyone know a new user joined (JSON format)
    await manager.broadcast({
        "event": "SYSTEM",
        "data": {"message": f"Client {client_id} joined the chat."}
    })

    try:
        # 2. Continuous listener loop for incoming frames
        while True:
            # Wait for data from this specific client
            data = await websocket.receive_text()
            
            try:
                # Enforce JSON payload rule: parse the incoming text
                parsed_data = json.loads(data)
                
                # Broadcast the valid JSON to all connected clients
                await manager.broadcast({
                    "event": "NOTIFICATION",
                    "data": {
                        "sender": client_id,
                        "payload": parsed_data
                    }
                })
                
            except json.JSONDecodeError:
                # If they send raw text instead of JSON, warn them personally
                error_msg = {
                    "event": "ERROR",
                    "data": {"message": "Plaintext is banned. Please send valid JSON."}
                }
                await manager.send_personal_message(error_msg, websocket)

    except WebSocketDisconnect:
        # 3. The Unhandled Disconnect Crash Ban: catch the disconnect gracefully
        manager.disconnect(websocket)
        
        # Notify remaining users
        await manager.broadcast({
            "event": "SYSTEM",
            "data": {"message": f"Client {client_id} has left."}
        })