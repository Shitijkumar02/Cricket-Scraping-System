from models.match import MatchModel, TeamModel

match = MatchModel(
    match_id="123",
    team1=TeamModel(
        name="India",
        short_name="IND"
    ),
    team2=TeamModel(
        name="Australia",
        short_name="AUS"
    )
)

print(match.model_dump())