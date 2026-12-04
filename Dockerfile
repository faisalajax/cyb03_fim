FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FIM_MONITORED_DIR=/srv/monitored \
    FIM_LOG_FILE=/app/data/fim_events.log \
    FIM_BASELINE_FILE=/app/data/baseline.json

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY config/ ./config/
COPY fim/ ./fim/
COPY src/ ./src/

RUN mkdir -p /app/data /srv/monitored

EXPOSE 5000

WORKDIR /app/src
CMD ["sh", "-c", "python3 watcher.py & exec python3 app.py"]
