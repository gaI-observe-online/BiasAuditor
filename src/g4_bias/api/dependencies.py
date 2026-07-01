"""G4 dependencies."""
from g4_bias.domain.logic import BiasAuditor
_auditor: BiasAuditor | None = None
async def get_bias_auditor() -> BiasAuditor:
    global _auditor
    if _auditor is None:
        _auditor = BiasAuditor()
    return _auditor
