# CYB-03 — File Integrity Monitoring (FIM) System

## Panduan Setup
1. Clone repo: `git clone <URL_REMOTE> cyb03_fim && cd cyb03_fim`
2. Virtualenv: `python3 -m venv .venv && source .venv/bin/activate`
3. Dependency: `pip install -r requirements.txt`
4. Config & Key: `cp config/config.example.yaml config/config.yaml && cp .env.example .env`
5. Generate HMAC key: `openssl rand -hex 32 > hmac.key && chmod 400 hmac.key`
