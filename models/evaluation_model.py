from mongoengine import *
from datetime import datetime

class Evaluation(Document):
    submission_id=ObjectIdField(required=True)
    judge_id=ObjectIdField(required=True)
    innovation_score=IntField(min_value=0, max_value=10,required=True)
    technical_score=IntField(min_value=0, max_value=10,required=True)
    uiux_score=IntField(min_value=0, max_value=10,required=True)
    presentation_score=IntField(min_value=0, max_value=10,required=True)
    total_score=IntField()
    feedback=StringField(required=True)
    evaluated_at=DateTimeField(default=datetime.utcnow)
meta = {
    'indexes': [
        {
            'fields': ['team_id', 'problem_id', 'hackathon_id'],
            'unique': True
        }
    ]
}