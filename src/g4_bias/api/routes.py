"""G4 API routes."""
from fastapi import APIRouter, Depends
from datetime import datetime
import uuid
from g4_bias.api.schemas import BiasAuditRequest, BiasAuditResult, BiasReportRequest, BiasReport
from g4_bias.api.dependencies import get_bias_auditor
from g4_bias.core.auth import User, require_scope
from g4_bias.core.metrics import record_audit

router = APIRouter()

@router.post("/audit", response_model=BiasAuditResult)
async def run_audit(request: BiasAuditRequest, user: User = Depends(require_scope("audit")), auditor = Depends(get_bias_auditor)) -> BiasAuditResult:
    result = auditor.audit(request)
    record_audit(request.model_id)
    return result

@router.post("/report", response_model=BiasReport)
async def generate_report(request: BiasReportRequest, user: User = Depends(require_scope("audit")), auditor = Depends(get_bias_auditor)) -> BiasReport:
    return auditor.generate_report(request)

@router.get("/metrics/{model_id}")
async def get_metrics(model_id: str, user: User = Depends(require_scope("audit")), auditor = Depends(get_bias_auditor)):
    return auditor.get_metrics(model_id)
