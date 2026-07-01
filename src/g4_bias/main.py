"""G4 Bias Auditor — FastAPI entrypoint."""
from fastapi import FastAPI
from contextlib import asynccontextmanager

from g4_bias.core.config import settings
from g4_bias.core.health import router as health_router
from g4_bias.core.metrics import instrument_app
from g4_bias.api.routes import router as api_router
from g4_bias.memory import ltm, stm, em


@asynccontextmanager
async def lifespan(app: FastAPI):
    await stm.connect(); await ltm.connect(); await em.connect()
    yield
    await stm.disconnect(); await ltm.disconnect(); await em.disconnect()

app = FastAPI(
    title="G4 Bias Auditor",
    description="Fairness auditing, bias detection, and equity metric tracking for GAI-OBSERVE",
    version="0.1.0",
    lifespan=lifespan,
)
instrument_app(app)
app.include_router(health_router)
app.include_router(api_router, prefix="")
