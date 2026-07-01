"""G4 API schemas."""
from pydantic import BaseModel, Field
from typing import Literal, Optional

class BiasAuditRequest(BaseModel):
    model_id: str
    dataset_id: str
    protected_attribute: str = "gender"
    metric_types: list[Literal["demographic_parity", "equalized_odds", "predictive_parity", "calibration"]] = ["demographic_parity"]
    threshold: float = 0.05

class FairnessMetric(BaseModel):
    metric_name: str
    group_a_value: float
    group_b_value: float
    disparity: float
    passed: bool

class BiasAuditResult(BaseModel):
    audit_id: str
    model_id: str
    dataset_id: str
    overall_fairness_score: float = Field(..., ge=0.0, le=100.0)
    metrics: list[FairnessMetric]
    recommendations: list[str]
    audited_at: str

class BiasReportRequest(BaseModel):
    model_id: str
    start_date: str
    end_date: str

class BiasReport(BaseModel):
    report_id: str
    model_id: str
    bias_trend: list[dict]
    summary: str
    generated_at: str
