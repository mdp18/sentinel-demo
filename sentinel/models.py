from datetime import datetime
from typing import Literal

from pydantic import BaseModel

Decision = Literal["approve", "review", "block"]


class Transaction(BaseModel):
    transaction_id: str
    customer_id: str
    amount: float
    currency: str
    timestamp: datetime
    merchant_category: str
    device_fingerprint: str
    ip_country: str
    card_country: str


class SignalResult(BaseModel):
    name: str
    fired: bool
    strength: float = 0.0
    detail: str = ""


class ScoreResult(BaseModel):
    transaction_id: str
    score: int
    decision: Decision
    signals: list[str]
