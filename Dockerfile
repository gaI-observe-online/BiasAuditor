# syntax=docker/dockerfile:1
FROM python:3.11-slim AS builder
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends gcc && rm -rf /var/lib/apt/lists/*
COPY pyproject.toml .
RUN pip install --user --no-cache-dir -e "."

FROM python:3.11-slim
WORKDIR /app
RUN groupadd -r gaigroup && useradd -r -g gaigroup gaiuser
COPY --from=builder /root/.local /home/gaiuser/.local
COPY src/ ./src/
COPY pyproject.toml .
RUN chown -R gaiuser:gaigroup /app
USER gaiuser
ENV PATH=/home/gaiuser/.local/bin:$PATH
EXPOSE 8011
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=8011
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8011/health')" || exit 1
CMD ["uvicorn", "g4_bias.main:app", "--host", "0.0.0.0", "--port", "8011", "--workers", "2"]
