# Dockerfile for SensitiveAI Moderation Service (Port 8000 local Docker, or PORT=7860 on HF Space).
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
    HF_HUB_DISABLE_XET=1 \
    HF_HOME=/home/user/.cache/huggingface \
    PORT=8000

WORKDIR /app

# 1) Install CPU-only PyTorch first (avoids ~2.5GB CUDA wheels)
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch

# 2) Install minimal runtime dependencies
COPY requirements-docker.txt ./requirements-docker.txt
RUN pip install -r requirements-docker.txt

# 3) Copy runtime code, configs, and ONLY the 2 active production checkpoints
COPY main.py ./main.py
COPY src ./src
COPY configs ./configs
COPY data/processed/lexicon ./data/processed/lexicon
COPY outputs/reports/sensitiveai-vi-custom/run_pointer.txt ./outputs/reports/sensitiveai-vi-custom/run_pointer.txt
COPY outputs/reports/sensitiveai-vi-custom/run_009/best_model ./outputs/reports/sensitiveai-vi-custom/run_009/best_model
COPY outputs/reports/sensitiveai-en-stage2/run_001/best_model ./outputs/reports/sensitiveai-en-stage2/run_001/best_model

RUN useradd -m -u 1000 user \
    && mkdir -p /home/user/.cache/huggingface \
    && chown -R user:user /app /home/user

USER user
ENV HOME=/home/user \
    PATH=/home/user/.local/bin:$PATH

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=120s --retries=3 \
    CMD curl -fsS "http://127.0.0.1:${PORT}/health" || exit 1

CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port ${PORT:-8000} --timeout-keep-alive 75 --workers 1"]
