from mongoengine import *
#helps mongodb work with python classes instead of working with raw data
from datetime import datetime

class User(Document):
    name=StringField(required=True)
    email=StringField(unique=True, required=True)
    password=StringField(required=True)
    dob=DateTimeField(required=True)
    role=StringField(required=True, choices=["user", "admin", "judge", "mentor"])
    phno=StringField(required=True)

    created_at=DateTimeField(default=datetime.utcnow)
    updated_at=DateTimeField(default=datetime.utcnow)

    is_active=BooleanField(default=True)

    college=StringField()
    profile_pic=StringField()

    skills=ListField(StringField())

    github=StringField()
    linkedin=StringField()

    meta={
        'collection': 'users'
    }

    def save(self, *args, **kwargs):
        self.updated_at=datetime.utcnow()
        return super(User, self).save(*args, **kwargs)