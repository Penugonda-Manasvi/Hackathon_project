import jwt
from datetime import datetime, timedelta
from flask import current_app
from werkzeug.security import check_password_hash, generate_password_hash
from models.user_model import User
import re

def is_valid_email(email):
    pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def register(data):
    if not data.get('name') or not data.get('email') or not data.get('password') or not data.get('dob') or not data.get('phno'):
        return {'error': 'Missing required fields'},400
    if not is_valid_email(data.get('email')):
        return {'error':'Invalid Email'},400
    exist=User.objects(email=data['email']).first()
    if exist:
        return {"error": "Email already exists"},409
    hashed=generate_password_hash(data['password'])
    dob=datetime.strptime(data['dob'], "%Y-%m-%d")
    user=User(
        name=data.get('name'),
        email=data.get('email'),
        password=hashed,
        dob=dob,
        college=data.get('college'),
        role='user',
        phno=data.get('phno'),
        skills=data.get('skills',[]),
        github=data.get('github'),
        linkedin=data.get('linkedin')
    )
    user.save()
    return {
    "message": "User Registered Successfully",
    "user_id": str(user.id)
}, 201

def login(data):
    email=data.get('email')
    password=data.get('password')
    user=User.objects(email=email).first()
    if not user:
        return {'error': "User does not exist"},404
    if not user.is_active:
        return {'error': 'Account is deactivated'},403
    if not check_password_hash(user.password, password):
        return {'error': 'Incorrect Password'},401
    if not email or not password:
        return {'error': 'Missing credentials'},400
    token=jwt.encode(
        {
            'user_id':str(user.id),
            'role': user.role,
            'exp':datetime.utcnow()+ timedelta(hours=24)
        },
        current_app.config['SECRET_KEY'],
            algorithm='HS256'
    )
    return {
        "token": token,
        "user":{
            "id": str(user.id),
            "name": user.name,
            "role": user.role
        }
    }, 200