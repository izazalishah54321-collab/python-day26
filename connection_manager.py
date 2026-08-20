import json
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        # Keeps track of all active websocket connections in memory
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        # Accept the handshake
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"New connection added. Total active: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        # Safely remove the socket if it exists in our pool
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            print(f"Connection removed. Total active: {len(self.active_connections)}")

    async def send_personal_message(self, message: dict, websocket: WebSocket):
        # The plaintext ban: ensuring we only send serialized JSON
        json_payload = json.dumps(message)
        await websocket.send_text(json_payload)

    async def broadcast(self, message: dict):
        # Convert dictionary to JSON string once, then send to everyone
        json_payload = json.dumps(message)
        for connection in self.active_connections:
            await connection.send_text(json_payload)

# Create a single instance to use across the app
manager = ConnectionManager()