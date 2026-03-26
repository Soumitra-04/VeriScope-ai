from pydantic import BaseModel
from typing import List, Literal


class Claim(BaseModel):
    claim: str
    entities: List[str]
    keywords: List[str]
    intent: Literal["factual", "comparison", "opinion"]
    type: Literal["verifiable", "subjective"]