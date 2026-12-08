# Multi-stage CPU-optimized Dockerfile for NeuroScan AI
FROM python:3.12-slim AS builder

WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt waitress

FROM python:3.12-slim AS runtime

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

COPY --from=builder /install /usr/local
COPY . .

RUN mkdir -p /app/instance /app/logs /app/chatbot/static/uploads /app/chatbot/static/reports

EXPOSE 5000
HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/login', timeout=3)" || exit 1

CMD ["python", "wsgi.py", "--host=0.0.0.0", "--port=5000", "--threads=4"]
