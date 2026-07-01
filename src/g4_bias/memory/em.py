"""Episodic Memory."""
import asyncio
from datetime import datetime
from typing import Any

class EM:
    def __init__(self): self._events = []; self._lock = asyncio.Lock()
    async def connect(self): pass
    async def disconnect(self): pass
    async def log_event(self, event_type: str, payload: Any):
        async with self._lock:
            self._events.append({"type": event_type, "payload": payload, "timestamp": datetime.utcnow().isoformat()})
    async def get_events(self, event_type: str | None = None, limit: int = 100) -> list[dict]:
        async with self._lock:
            events = self._events
            if event_type: events = [e for e in events if e["type"] == event_type]
            return events[-limit:]
