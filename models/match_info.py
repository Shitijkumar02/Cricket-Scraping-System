from pydantic import BaseModel
from typing import List, Optional


class MatchInfoModel(BaseModel):

    match_id: str

    series_name: Optional[str] = None

    team1: Optional[str] = None
    team2: Optional[str] = None

    match_date: Optional[str] = None
    match_time: Optional[str] = None

    venue: Optional[str] = None

    weather: Optional[str] = None

    on_field_umpires: List[str] = []

    third_umpire: Optional[str] = None

    referee: Optional[str] = None