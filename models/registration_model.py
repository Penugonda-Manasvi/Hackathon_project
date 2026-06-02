from mongoengine import *
from datetime import datetime

class Registration(Document):
    team_id=ObjectIdField(required=True)
    hackathon_id=ObjectIdField(required=True)
    idea=StringField(required=True)
    registered_at=DateTimeField(default=datetime.utcnow)
    status=StringField(
    default="pending",
    choices=["pending", "approved", "rejected"]
)
    meta = {
    'indexes': [
        {
            'fields': ['team_id', 'hackathon_id'],
            'unique': True
        }
    ]
}
    