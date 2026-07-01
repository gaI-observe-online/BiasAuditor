"""G4 metrics."""
from prometheus_client import Counter, Info, make_asgi_app
from fastapi import FastAPI
info = Info("g4_bias", "G4 Bias Auditor metadata")
audits_total = Counter("g4_bias_audits_total", "Bias audits", ["model_id"])
info.info({"version": "0.1.0", "service": "g4-bias-auditor"})
def instrument_app(app: FastAPI) -> None:
    app.mount("/metrics", make_asgi_app())
def record_audit(model_id: str) -> None:
    audits_total.labels(model_id=model_id).inc()
