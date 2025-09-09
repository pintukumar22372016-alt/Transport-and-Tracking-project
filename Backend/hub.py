# hub.py
import asyncio
from fastapi import WebSocket

class Hub:
    def __init__(self):
        self.route_clients = {}
        self.stop_clients = {}
        self._lock = asyncio.Lock()

    async def connect_route(self, route_id: int, ws: WebSocket):
        await ws.accept()
        async with self._lock:
            self.route_clients.setdefault(route_id, set()).add(ws)

    async def connect_stop(self, stop_id: int, ws: WebSocket):
        await ws.accept()
        async with self._lock:
            self.stop_clients.setdefault(stop_id, set()).add(ws)

    async def broadcast_route(self, route_id: int, payload: dict):
        async with self._lock:
            clients = list(self.route_clients.get(route_id, set()))
        for ws in clients:
            try: await ws.send_json(payload)
            except Exception: await self._safe_remove(ws)

    async def broadcast_stop(self, stop_id: int, payload: dict):
        async with self._lock:
            clients = list(self.stop_clients.get(stop_id, set()))
        for ws in clients:
            try: await ws.send_json(payload)
            except Exception: await self._safe_remove(ws)

    async def _safe_remove(self, ws: WebSocket):
        async with self._lock:
            for d in (self.route_clients, self.stop_clients):
                for k in list(d.keys()):
                    if ws in d[k]:
                        d[k].remove(ws)

hub = Hub()
