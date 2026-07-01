# G4 Bias Auditor

| | |
|---|---|
| **Persona** | G4 Bias Auditor |
| **Port** | 8011 |
| **Purpose** | Fairness auditing, bias detection, and equity metric tracking |

## Capabilities

- Demographic parity and equalized odds analysis
- Bias detection across model outputs and datasets
- Fairness metric dashboards and reporting
- Adversarial bias testing and red-teaming
- Equity recommendations and mitigation strategies

## Quick Start

```bash
pip install -e ".[dev]"
uvicorn g4_bias.main:app --reload --port 8011
```

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/health` | GET | Service health |
| `/metrics` | GET | Prometheus metrics |

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `G2_AUTH_ENABLED` | `true` | Enable JWT auth |
| `G2_PROMETHEUS_PORT` | `8111` | Metrics port |
