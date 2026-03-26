from pydantic import BaseModel


class Verdict(BaseModel):
    verdict: str
    confidence: float
    support_score: float
    contradict_score: float