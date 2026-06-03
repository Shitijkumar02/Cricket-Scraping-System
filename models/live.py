from pydantic import BaseModel
from datetime import datetime


class LiveModel(BaseModel):

    match_id: str

    batting_team: str | None = None

    score: str | None = None

    overs: str | None = None

    striker: str | None = None

    non_striker: str | None = None

    bowler: str | None = None

    partnership: str | None = None

    crr: str | None = None

    rrr: str | None = None

    commentary: list = []

    updated_at: datetime = datetime.utcnow()