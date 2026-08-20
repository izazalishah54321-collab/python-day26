# Day 26: WebSocket Notification Engine

This project implements a real-time, bidirectional WebSocket server using FastAPI to replace standard HTTP polling.

## How to Run
1. Install dependencies: `pip install fastapi uvicorn`
2. Start the server: `uvicorn main:app --reload`

## Connection Details
* **WebSocket URL Path:** `ws://localhost:8000/ws/{client_id}`
* **Protocol:** HTTP 101 Switching Protocols to WebSocket

## JSON Frame Structures

**Note:** Raw plaintext strings are strictly prohibited. All communication must use structured JSON.

### 1. Sending a Message (Client to Server)
Send this payload from your frontend or Postman:
```json
{
  "message": "Hello from the frontend!"
}