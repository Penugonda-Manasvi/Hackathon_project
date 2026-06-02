from mongoengine import *
from datetime import datetime

class Leaderboard(Document):
    team_id=ObjectIdField(required=True)
    hackathon_id=ObjectIdField(required=True)
    total_score=IntField(required=True)
    rank=IntField(required=True)
    position=IntField(required=True)
    updated_at=DateTimeField(default=datetime.utcnow)

    meta = {
    'indexes': [
        {
            'fields': ['team_id', 'hackathon_id'],
            'unique': True
        }
    ]
}
