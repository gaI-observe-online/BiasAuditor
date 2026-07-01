"""G4 domain models."""
from pydantic import BaseModel
from typing import Literal

class DisparityMetric(BaseModel):
    attribute: str
    metric_type: Literal["demographic_parity", "equalized_odds", "predictive_parity"]
    disparity_score: float
    threshold: float
    passed: bool
