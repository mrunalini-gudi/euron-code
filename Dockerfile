# ---------- build layer (requirements cached across code changes) ----------
FROM python:3.14-slim AS builder

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/inst -r requirements.txt

# ---------- runtime layer ----------
FROM python:3.14-slim

RUN useradd -m appuser

COPY --from=builder /inst /usr/local

WORKDIR /app
COPY app/ ./app/
COPY static/ ./static/

USER appuser

EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
