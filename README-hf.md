---
title: Frevia AI Moderation Service
emoji: 🛡️
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
pinned: false
---

# Frevia AI Moderation Service

Hybrid Vietnamese + English content moderation FastAPI service (Rule Engine + Language Router + Fine-tuned mDeBERTa-v3 / English classifier).

## Endpoints
- `GET /health`
- `POST /api/v1/moderation/analyze`
- `POST /api/v1/moderation/batch`
- `GET /docs`
