from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Any
import logging
import os
import threading
import unicodedata
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("sensitiveai-api")


def _warmup_moderation_models() -> None:
    """Run one tiny inference at startup so PyTorch CPU kernels & tokenizers stay hot."""
    if not HYBRID_AVAILABLE or _fusion is None:
        return
    try:
        _fusion.analyze("xin chào frevia warmup")
        _fusion.analyze("hello frevia warmup")
        logger.info("Moderation AI warmup completed.")
    except Exception as exc:
        logger.warning("Moderation AI warmup skipped: %s", exc)


@asynccontextmanager
async def _lifespan(_app: FastAPI):
    threading.Thread(
        target=_warmup_moderation_models, name="moderation-warmup", daemon=True
    ).start()
    yield


app = FastAPI(
    title="SensitiveAI Moderation Service",
    version="1.1.0",
    lifespan=_lifespan,
)

# ---------------------------------------------------------------------------
# Hybrid moderation: Rule Engine + Language Detection + AI Classifiers
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
AI_MODELS_LOADED: List[str] = []
HYBRID_ERROR: Optional[str] = None

try:
    from src.fusion.lang_aware_fusion import LangAwareFusion
    from src.inference.predictor import CheckpointPredictor
    from src.langid.detector import LanguageDetector
    from src.routing.language_router import LanguageRouter

    _detector = LanguageDetector()
    _router_cfg = BASE_DIR / "configs" / "language_router_tuned.yaml"
    if not _router_cfg.is_file():
        _router_cfg = BASE_DIR / "configs" / "language_router.yaml"
    _router = LanguageRouter.from_config_files(router_config_path=_router_cfg)

    def _resolve_vi_checkpoint() -> Path:
        base = BASE_DIR / "outputs" / "reports" / "sensitiveai-vi-custom"
        ptr = base / "run_pointer.txt"
        run_name = ptr.read_text(encoding="utf-8").strip() if ptr.is_file() else "run_009"
        return base / run_name / "best_model"

    _models: dict[str, Any] = {}
    _vi_ckpt = _resolve_vi_checkpoint()
    if _vi_ckpt.is_dir():
        _models["vi"] = CheckpointPredictor(_vi_ckpt, head="custom", max_length=256)
        AI_MODELS_LOADED.append("vi:sensitiveai-vi-custom")
    else:
        logger.warning("Vietnamese AI checkpoint not found at %s", _vi_ckpt)

    _en_ckpt = BASE_DIR / "outputs" / "reports" / "sensitiveai-en-stage2" / "run_001" / "best_model"
    if _en_ckpt.is_dir():
        _models["en"] = CheckpointPredictor(_en_ckpt, head="standard", max_length=128)
        AI_MODELS_LOADED.append("en:sensitiveai-en-stage2")
    else:
        logger.warning("English AI checkpoint not found at %s", _en_ckpt)

    _fusion = LangAwareFusion(
        router=_router,
        models=_models,
        alphas=_router.config.alphas,
    )
    HYBRID_AVAILABLE = True
    logger.info("Hybrid AI+Rule moderation ready (models=%s)", AI_MODELS_LOADED)
except Exception as exc:  # pragma: no cover - defensive fallback
    HYBRID_ERROR = f"{type(exc).__name__}: {exc}"
    logger.warning("Hybrid system unavailable, falling back to keyword heuristic: %s", exc)
    _detector = None
    _router = None
    _fusion = None
    HYBRID_AVAILABLE = False


def _looks_vietnamese(text: str) -> bool:
    """Dependency-free fallback: Vietnamese text carries diacritics."""
    for char in text:
        if char in "ăâđêôơưĂÂĐÊÔƠƯ":
            return True
        if unicodedata.combining(char):
            return True
    return False


def detect_language(text: str) -> str:
    """Return one of ``vi``, ``en``, ``mix``, ``other``."""
    if _detector is not None:
        return _detector.detect(text).lang
    return "vi" if _looks_vietnamese(text) else "en"


def _message_lang(lang: str) -> str:
    """Pick the message language for a detection verdict."""
    if lang in ("vi", "en"):
        return lang
    if lang == "mix":
        return "vi"
    return "en"


# ---------------------------------------------------------------------------
# Localized notification messages
# ---------------------------------------------------------------------------
DECISION_MESSAGES = {
    "BLOCK": {
        "vi": "Nội dung của bạn chứa từ ngữ không phù hợp nên đã bị chặn.",
        "en": "Your content contains inappropriate language and has been blocked.",
    },
    "REVIEW": {
        "vi": "Nội dung của bạn đang chờ kiểm duyệt viên xem xét.",
        "en": "Your content is pending review by a moderator.",
    },
    "ALLOW": {
        "vi": "Nội dung của bạn đã được duyệt và hiển thị công khai.",
        "en": "Your content has been approved and is now public.",
    },
}

RECOMMENDATIONS = {
    "BLOCK": {
        "vi": "Vui lòng chỉnh sửa nội dung và đăng lại sau khi loại bỏ từ ngữ vi phạm.",
        "en": "Please edit the content and resubmit after removing the violating language.",
    },
    "REVIEW": {
        "vi": "Vui lòng chờ trong giây lát, nội dung sẽ hiển thị sau khi được duyệt.",
        "en": "Please wait; the content will appear once it has been approved.",
    },
    "ALLOW": {
        "vi": "Không cần thao tác thêm.",
        "en": "No further action is required.",
    },
}

RISK_BY_DECISION = {"BLOCK": "HIGH", "REVIEW": "MEDIUM", "ALLOW": "LOW"}

# Combined bilingual wording for code-mixed content.
SEPARATOR = " / "


def _localized(table: dict, decision: str, lang: str) -> str:
    """Return a localized sentence, bilingual for ``mix``."""
    key = decision.upper()
    messages = table[key]
    if lang == "mix":
        return messages["vi"] + SEPARATOR + messages["en"]
    return messages[_message_lang(lang)]


class ModerationRequest(BaseModel):
    text: str
    context: Optional[str] = None


class BatchModerationRequest(BaseModel):
    items: List[ModerationRequest]


class ModerationResponse(BaseModel):
    decision: str  # BLOCK, REVIEW, ALLOW
    score: float
    categories: List[str]
    matches: Optional[List[Any]] = None
    risk: Optional[str] = None
    recommendation: Optional[str] = None
    language: Optional[str] = None
    message: Optional[str] = None


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "sensitiveai-moderation",
        "hybrid_available": HYBRID_AVAILABLE,
        "ai_models": AI_MODELS_LOADED,
        **({"hybrid_error": HYBRID_ERROR} if HYBRID_ERROR else {}),
    }


@app.post("/api/v1/moderate", response_model=ModerationResponse)
def moderate_content(request: ModerationRequest):
    if not request.text or not request.text.strip():
        raise HTTPException(
            status_code=422,
            detail="Nội dung không được để trống / Content must not be empty.",
        )

    text_lower = request.text.lower()
    language = detect_language(request.text)

    # Try hybrid system (LanguageRouter rule engine + VI/EN Transformer AI + fusion)
    if HYBRID_AVAILABLE and _fusion is not None:
        try:
            fused = _fusion.analyze(request.text)
            language = fused.lang or language
            p_hate = float(fused.fused_scores.get("HATE", 0.0))
            p_off = float(fused.fused_scores.get("OFFENSIVE", 0.0))
            p_clean = float(fused.fused_scores.get("CLEAN", 0.0))
            violation_score = max(p_hate, p_off)
            raw_matches = fused.matches or []

            if fused.label == "HATE" or violation_score >= 0.50:
                decision = "BLOCK"
                score = round(min(0.99, violation_score), 4)
                categories = []
                if p_hate >= 0.30 or fused.label == "HATE":
                    categories.append("HATE")
                if p_off >= 0.30 or fused.label == "OFFENSIVE":
                    categories.append("OFFENSIVE")
                matches = raw_matches
            elif fused.label == "OFFENSIVE" or violation_score >= 0.30:
                decision = "REVIEW"
                score = round(violation_score, 4)
                categories = ["OFFENSIVE" if p_off >= p_hate else "HATE"]
                matches = raw_matches
            else:
                decision = "ALLOW"
                score = round(p_clean, 4)
                categories = []
                matches = []
        except Exception as e:
            logger.warning("Hybrid AI+Rule failed, falling back to keyword heuristic: %s", e)
            decision, score, categories, matches = _fallback_heuristic(text_lower)
    else:
        # Fallback to simple keyword heuristic
        decision, score, categories, matches = _fallback_heuristic(text_lower)

    return ModerationResponse(
        decision=decision,
        score=score,
        categories=categories,
        matches=matches,
        risk=RISK_BY_DECISION[decision],
        recommendation=_localized(RECOMMENDATIONS, decision, language),
        language=language,
        message=_localized(DECISION_MESSAGES, decision, language),
    )


def _fallback_heuristic(text_lower: str):
    """Fallback keyword-based moderation when rule engine unavailable."""
    toxic_keywords = [
        # Vietnamese
        "xấu", "tệ", "ngu", "đần", "dm", "vl", "đm", "cút", "lừa đảo",
        # English
        "fuck", "shit", "bitch", "asshole", "bastard", "damn", "cunt", "dick", "piss", "hell",
        "motherfucker", "fucker", "bullshit", "horseshit", "crap", "wtf", "stfu", "gtfo",
        # Common Vietnamese-English mixed
        "fucking", "shitting", "bitching",
    ]
    found = [kw for kw in toxic_keywords if kw in text_lower]

    if len(found) > 0:
        return "BLOCK", 0.95, ["TOXIC", "HATE"], found
    elif "?" in text_lower and len(text_lower) > 50:
        return "REVIEW", 0.6, ["SUSPICIOUS"], []
    else:
        return "ALLOW", 0.05, [], []


@app.post("/api/v1/moderate/batch", response_model=List[ModerationResponse])
def moderate_batch(request: BatchModerationRequest):
    return [moderate_content(item) for item in request.items]


if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", "8000"))
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=False,
        timeout_keep_alive=75,
    )
