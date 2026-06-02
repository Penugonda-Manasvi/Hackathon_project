from models.user_model import User
from datetime import datetime
from bson import ObjectId 
from services.auth_service import is_valid_email

def get_all_users():
    users=User.objects()
    if users.count() == 0:
        return [], 200
    result=[]
    for i in users:
        result.append({
            'id': str(i.id),
            'name': i.name,
            'email': i.email,
            'role': i.role,
            'phno': i.phno,
            'college': i.college,
            'github': i.github,
            'linkedin': i.linkedin,
            'skills':i.skills,
            'is_active': i.is_active
        })
    return result, 200

def get_user(user_id):
    i=User.objects(id=ObjectId(user_id)).first()
    if not i:
        return {
            'error': 'User not found'
        },404
    return {
        'id': str(i.id),
        'name': i.name,
        'email': i.email,
        'role': i.role,
        'phno': i.phno,
        'college': i.college,
        'github': i.github,
        'linkedin': i.linkedin,
        'skills':i.skills,
        'is_active': i.is_active
    },200

def update_user(data,user_id):
    i=User.objects(id=ObjectId(user_id)).first()
    if not i:
        return {
            'error': 'User not found'
        },404
    if data.get('email'):
        if not is_valid_email(data.get('email')):
            return {
                'error': 'Invalid email'
            }, 400
        exist = User.objects(email=data.get('email')).first()
        if exist and str(exist.id) != user_id:
            return {
                'error': 'Email already exists'
            }, 400

    i.name=data.get('name', i.name)
    i.email=data.get('email', i.email)
    i.phno=data.get('phno', i.phno)
    i.github=data.get('github', i.github)
    i.linkedin=data.get('linkedin', i.linkedin)
    i.skills=data.get('skills', i.skills)
    i.college = data.get('college', i.college)
    i.updated_at=datetime.utcnow()
    i.save()
    return {
        'message': 'User updated successfully',
        'name': i.name,
        'email': i.email,
        'role': i.role,
        'phno': i.phno,
        'college': i.college,
        'github': i.github,
        'linkedin': i.linkedin,
        'skills':i.skills
    }, 200

def deactivate_user(user_id):
    i=User.objects(id=ObjectId(user_id)).first()
    if not i:
        return {
            'error': 'User does not exist'
        },404
    if i.is_active:
        i.is_active=False
        i.save()
        return {
            'message': 'User deactivated'
        }, 200
    else:
        return {
            'error': 'User already deactivated'
        }, 200
    
def delete_user(user_id):
    i=User.objects(id=ObjectId(user_id)).first()
    if not i:
        return {
            'error': 'User does not exist'
        }, 404
    i.delete()
    return {
        'message': 'User deleted Successfully'
    }, 200