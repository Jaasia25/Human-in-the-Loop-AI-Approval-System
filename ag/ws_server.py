import asyncio
import websockets
import json
from agentic_approval_system import orchestrator, approval_store

connected_clients = set()

async def handler(websocket, path):
    connected_clients.add(websocket)
    try:
        # Send initial pending approvals
        pending = approval_store.get_pending()
        await websocket.send(json.dumps({"type": "pending", "approvals": pending}))
        
        async for message in websocket:
            msg = json.loads(message)
            if msg["type"] == "human_approval":
                orchestrator.handle_human_approval(
                    approval_id=msg["approval_id"],
                    decision=msg["decision"],
                    notes=msg.get("notes")
                )
                # Notify all dashboards
                pending = approval_store.get_pending()
                for client in connected_clients:
                    await client.send(json.dumps({"type": "pending", "approvals": pending}))
    finally:
        connected_clients.remove(websocket)

start_server = websockets.serve(handler, "localhost", 6789)
print("🟢 WebSocket server running at ws://localhost:6789")

asyncio.get_event_loop().run_until_complete(start_server)
asyncio.get_event_loop().run_forever()
