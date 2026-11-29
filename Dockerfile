<<<<<<< HEAD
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
=======
# ---------- build layer (requirements cached across code changes) ----------
FROM python:3.14-slim AS builder

RUN pip install --no-cache-dir --prefix=/inst -r requirements.txt

# ---------- runtime layer ----------
FROM python:3.14-slim

RUN useradd -m appuser

COPY --from=builder /inst /usr/local
COPY app/ ./app/
COPY static/ ./static/

USER appuser

>>>>>>> 036e18f1951158c84ad33b557d69ef35124ae3b3
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
