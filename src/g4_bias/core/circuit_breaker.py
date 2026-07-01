"""Circuit breaker."""
from enum import Enum
from datetime import datetime, timedelta
import asyncio

class State(Enum):
    CLOSED = "closed"; OPEN = "open"; HALF_OPEN = "half_open"

class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, recovery_timeout: int = 30):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.state = State.CLOSED
        self.failures = 0
        self.last_failure_time = None
        self._lock = asyncio.Lock()

    async def call(self, coro):
        async with self._lock:
            if self.state == State.OPEN:
                if self.last_failure_time and datetime.utcnow() - self.last_failure_time > timedelta(seconds=self.recovery_timeout):
                    self.state = State.HALF_OPEN
                else:
                    raise Exception("Circuit breaker OPEN")
        try:
            result = await coro
            async with self._lock:
                self.failures = 0; self.state = State.CLOSED
            return result
        except Exception as e:
            async with self._lock:
                self.failures += 1; self.last_failure_time = datetime.utcnow()
                if self.failures >= self.failure_threshold:
                    self.state = State.OPEN
            raise e
