from mongoengine import *
from datetime import datetime

class Submission(Document):
    team_id=ObjectIdField(required=True)
    problem_id=ObjectIdField(required=True)
    hackathon_id=ObjectIdField(required=True)
    github_link=StringField(required=True)
    demo_link=StringField(required=True)
    ppt_link=StringField(required=True)
    submitted_at=DateTimeField(default=datetime.utcnow)
    status = StringField(default='pending')
    score=FloatField(default=0)
    meta = {
    'indexes': [
        {
            'fields': ['team_id', 'problem_id', 'hackathon_id'],
            'unique': True
        }
    ]
}