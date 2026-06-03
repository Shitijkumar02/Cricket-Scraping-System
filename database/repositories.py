from database.connection import MongoDB


class MatchRepository:

    def __init__(self, db):
        self.db = db

    def save_match(self, data):
        self.db.matches.insert_one(data)

    def save_match_info(self, data):
        self.db.match_info.insert_one(data)

    def save_live(self, data):
        self.db.live_scores.insert_one(data)

    def save_scorecard(self, data):
        self.db.scorecards.insert_one(data)

    def save_squad(self, data):
        self.db.squads.insert_one(data)
    
    def save_match_info(self, data):
        self.db.match_info.insert_one(data)

    def save_live_score(self, data):
        self.db.live_scores.insert_one(data)

    def save_scorecard(self, data):
        self.db.scorecards.insert_one(data)
    
