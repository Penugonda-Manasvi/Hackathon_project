from mongoengine import *
from datetime import datetime

class Team(Document):
    team_name=StringField(unique=True, required=True)
    leader_id=ObjectIdField(required=True)
    members=ListField(ObjectIdField(), required=True)
    size=IntField(required=True)
    created_at=DateTimeField(default=datetime.utcnow)
    updated_at=DateTimeField(default=datetime.utcnow)