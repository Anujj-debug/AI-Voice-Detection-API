from pydantic import BaseModel


class DetectRequest(BaseModel):
    audio_base64: str
