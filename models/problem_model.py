from mongoengine import *
from datetime import datetime

class Problem(Document):
    hackathon_id=ObjectIdField(required=True)
    title=StringField(required=True)
    difficulty=StringField(required=True)
    created_at=DateTimeField(default=datetime.utcnow)
    updated_at=DateTimeField(default=datetime.utcnow)
    description=StringField(required=True)
    domain=StringField(required=True)