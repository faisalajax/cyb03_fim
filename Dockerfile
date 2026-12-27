FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    FLASK_DEBUG=false \
    FIM_MONITORED_DIR=/srv/monitored \
    FIM_LOG_FILE=/app/data/fim_events.log \
    FIM_BASELINE_FILE=/app/data/baseline.json

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY config/ ./config/
COPY fim/ ./fim/
COPY src/ ./src/

RUN groupadd -g 1000 fimuser \
    && useradd -u 1000 -g 1000 -m -s /usr/sbin/nologin fimuser \
    && mkdir -p /app/data /srv/monitored \
    && chown 1000:1000 /app/data /srv/monitored \
    && chmod -R go-w /app/config /app/fim /app/src \
    && chown root:1000 /app/config && chmod 750 /app/config \
    && if [ -f /app/config/config.yaml ]; then chown root:1000 /app/config/config.yaml && chmod 640 /app/config/config.yaml; fi

USER 1000:1000

EXPOSE 5000

WORKDIR /app/src
CMD ["sh", "-c", "python3 watcher.py & exec python3 app.py"]
