"""Short-Term Memory."""
import asyncio
from typing import Any, Optional

class STM:
    def __init__(self): self._cache = {}; self._lock = asyncio.Lock()
    async def connect(self): pass
    async def disconnect(self): self._cache.clear()
    async def get(self, key: str) -> Optional[Any]:
        async with self._lock: return self._cache.get(key)
    async def set(self, key: str, value: Any, ttl: int = 300):
        async with self._lock: self._cache[key] = value
    async def delete(self, key: str):
        async with self._lock: self._cache.pop(key, None)
