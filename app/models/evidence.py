from pydantic import BaseModel
from typing import Literal


class Evidence(BaseModel):
    statement: str
    stance: Literal["support", "contradict"]
    confidence: float