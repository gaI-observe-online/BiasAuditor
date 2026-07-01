"""Long-Term Memory."""
import json, os
from typing import Any, Optional

class LTM:
    def __init__(self, base: str = "/data/ltm"): self._base = base
    async def connect(self): os.makedirs(self._base, exist_ok=True)
    async def disconnect(self): pass
    def store(self, key: str, value: Any):
        with open(os.path.join(self._base, f"{key}.json"), "w") as f:
            json.dump(value, f)
    async def get(self, key: str) -> Optional[Any]:
        path = os.path.join(self._base, f"{key}.json")
        if not os.path.exists(path): return None
        with open(path) as f: return json.load(f)
