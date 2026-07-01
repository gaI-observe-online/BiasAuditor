"""G4 bias audit logic."""
from datetime import datetime
import uuid
from g4_bias.api.schemas import BiasAuditRequest, BiasAuditResult, FairnessMetric, BiasReportRequest, BiasReport

class BiasAuditor:
    def __init__(self):
        self._history = {}

    def audit(self, request: BiasAuditRequest) -> BiasAuditResult:
        metrics = []
        for metric_type in request.metric_types:
            disparity = 0.03 if metric_type == "demographic_parity" else 0.07
            passed = disparity < request.threshold
            metrics.append(FairnessMetric(metric_name=metric_type, group_a_value=0.85, group_b_value=0.85 - disparity, disparity=disparity, passed=passed))
        score = sum(1 for m in metrics if m.passed) / len(metrics) * 100 if metrics else 100.0
        result = BiasAuditResult(audit_id=str(uuid.uuid4()), model_id=request.model_id, dataset_id=request.dataset_id, overall_fairness_score=score, metrics=metrics, recommendations=["Review flagged attributes", "Retrain with balanced data"] if score < 100 else [], audited_at=datetime.utcnow().isoformat())
        self._history.setdefault(request.model_id, []).append(result)
        return result

    def generate_report(self, request: BiasReportRequest) -> BiasReport:
        history = self._history.get(request.model_id, [])
        return BiasReport(report_id=str(uuid.uuid4()), model_id=request.model_id, bias_trend=[{"date": r.audited_at, "score": r.overall_fairness_score} for r in history[-10:]], summary="Bias audit trend analysis", generated_at=datetime.utcnow().isoformat())

    def get_metrics(self, model_id: str) -> list[dict]:
        history = self._history.get(model_id, [])
        if not history:
            return []
        return [m.model_dump() for m in history[-1].metrics]
