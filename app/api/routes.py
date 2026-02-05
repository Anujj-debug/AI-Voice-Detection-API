from fastapi import APIRouter, Depends, HTTPException
import time

from app.schemas.request import DetectRequest
from app.schemas.response import DetectResponse
from app.core.security import verify_api_key

from app.services.audio_processor import base64_audio_to_waveform
from app.services.model_inference import infer_ai_probability
from app.services.classifier import classify_from_probability
from app.services.explanation import generate_explanation
from app.utils.audio_stats import extract_audio_stats

router = APIRouter()


@router.post("/detect", response_model=DetectResponse)
def detect_voice(
    payload: DetectRequest,
    _: str = Depends(verify_api_key),
):
    try:
        # Start latency timer
        start_time = time.time()

        # Phase 2: Audio processing
        waveform = base64_audio_to_waveform(payload.audio_base64)

        # Phase 3: Model inference
        ai_probability = infer_ai_probability(waveform)

        # Phase 4: Classification + confidence
        classification, confidence = classify_from_probability(ai_probability)

        # Phase 5: Explanation
        stats = extract_audio_stats(waveform)
        explanation = generate_explanation(
            classification=classification,
            confidence=confidence,
            stats=stats
        )

        # Processing time
        processing_time = round(time.time() - start_time, 3)

        return DetectResponse(
            classification=classification,
            confidence=confidence,
            explanation=explanation,
            processing_time_sec=processing_time
        )

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
def health_check():
    return {"status": "ok"}
