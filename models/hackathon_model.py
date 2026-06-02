from mongoengine import *
from datetime import datetime

class Hackathon(Document):
    title=StringField(required=True)
    theme=StringField(required=True)
    start_date=DateTimeField(required=True)
    end_date=DateTimeField(required=True)
    created_at=DateTimeField(default=datetime.utcnow)
    updated_at=DateTimeField(default=datetime.utcnow)