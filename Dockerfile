# Dockerfile for SensitiveAI Moderation Service - Hugging Face Docker Space (CPU, 16GB RAM free).
FROM python:3.11-slim-bookworm

RUN apt-get update && apt-get install -y --no-install-recommends \
        libgomp1 \
        curl \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYTHONIOENCODING=utf-8 \
    HF_HOME=/home/user/.cache/huggingface

WORKDIR /app

# 1) Install CPU-only PyTorch first
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch

# 2) Install minimal runtime dependencies
COPY requirements-docker.txt ./requirements-docker.txt
RUN pip install -r requirements-docker.txt

# 3) Copy runtime code, configs, and checkpoints
COPY main.py ./main.py
COPY src ./src
COPY configs ./configs
COPY outputs ./outputs

RUN useradd -m -u 1000 user
RUN chown -R user:user /app
USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

EXPOSE 7860
ENV PORT=7860

HEALTHCHECK --interval=30s --timeout=5s --start-period=180s --retries=3 \
    CMD curl -fsS "http://127.0.0.1:${PORT}/health" || exit 1

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT} --workers 1"]
