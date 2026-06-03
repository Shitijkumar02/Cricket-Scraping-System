from pydantic import BaseModel
from datetime import datetime


class ScorecardModel(BaseModel):

    match_id: str

    innings_score: str | None = None

    batting: list = []

    bowling: list = []

    partnerships: list = []

    extras: str | None = None

    updated_at: datetime = datetime.utcnow()