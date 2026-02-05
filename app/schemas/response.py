from pydantic import BaseModel


class DetectResponse(BaseModel):
    classification: str
    confidence: float
    explanation: str
    processing_time_sec: float
