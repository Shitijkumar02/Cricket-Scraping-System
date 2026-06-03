from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TeamModel(BaseModel):
    name: str
    short_name: Optional[str] = None


class VenueModel(BaseModel):
    name: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None


class MatchModel(BaseModel):
    match_id: str

    team1: TeamModel
    team2: TeamModel

    match_name: Optional[str] = None
    series_name: Optional[str] = None
    format: Optional[str] = None

    venue: Optional[VenueModel] = None

    match_time: Optional[datetime] = None

    status: str = "upcoming"

    match_url: Optional[str] = None

    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()