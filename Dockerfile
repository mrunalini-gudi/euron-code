# ---- base ----
FROM python:3.12-slim

# ---- non-root user ----
RUN groupadd -r appuser && useradd -r -g appuser -m appuser

# ---- dependencies (layer-cached — runtime only) ----
RUN pip install --no-cache-dir fastapi uvicorn pydantic && rm -rf /root/.cache

# ---- application code ----
WORKDIR /app
COPY app/ ./app/

# ---- run ----
USER appuser
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
