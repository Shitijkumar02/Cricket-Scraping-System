from pydantic import BaseModel


class PlayerModel(BaseModel):
    name: str
    role: str


class SquadModel(BaseModel):
    match_id: str
    team_name: str
    players: list[PlayerModel]