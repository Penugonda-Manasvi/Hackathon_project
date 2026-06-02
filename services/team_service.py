from models.team_model import Team
from models.user_model import User
from bson import ObjectId
from datetime import datetime

def create_team(data):
    if not data.get('team_name') or not data.get('leader_id'):
        return {
            'error': 'missing required fields'
        }, 400
    leader = User.objects(id=ObjectId(data.get('leader_id'))).first()
    if not leader or leader.role != "user":
        return {'error': 'Only users can create teams'}, 400
    exist = Team.objects(team_name=data.get('team_name')).first()
    if exist:
        return {'error':'team name already exists'},400
    t=Team(
        team_name=data.get('team_name'),
        leader_id=ObjectId(data.get('leader_id')),
        members=[ObjectId(data.get('leader_id'))]       ,
        size=1
    )
    t.save()
    return {
        'message':'Team created successfully'
    }, 201

def get_all_teams():
    t=Team.objects()
    if t.count()==0:
        return [], 200
    result=[]
    for i in t:
        result.append({
            'id': str(i.id),
            'team_name':i.team_name,
            "leader_id":str(i.leader_id),
            "members":[str(j) for j in i.members],
            'size':i.size
        })
    return result, 200

def get_team(id):
    i=Team.objects(id=ObjectId(id)).first()
    if not i:
        return {
            'error': 'team does not exist'
        }, 404
    return {
        'id': str(i.id),
        'team_name':i.team_name,
        "leader_id":str(i.leader_id),
        "members":[str(j) for j in i.members],
        'size':i.size
    }, 200

def add_member(data,team_id):
    i=Team.objects(id=ObjectId(team_id)).first()
    if not i:
        return {
            'error': 'team does not exist'
        }, 404
    if i.size>=5:
        return {
            'error': 'size of team is limited to 5'
        }, 400
    if not data.get('user_id'):
        return {'error': 'Invalid user id'}, 400
    u=ObjectId(data.get('user_id'))
    user = User.objects(id=u).first()
    if not user or user.role != "user":
        return {'error': 'Only users can join team'}, 400
    if u in i.members:
        return {
            'error': 'duplicate members not allowed'
        }, 400
    i.members.append(u)
    i.size+=1
    i.save()
    return {
        'message': 'member added',
        'id': str(i.id),
        'team_name':i.team_name,
        "leader_id":str(i.leader_id),
        "members":[str(j) for j in i.members],
        'size':i.size
    }, 200

def remove_member(data,team_id):
    i=Team.objects(id=ObjectId(team_id)).first()
    if not i:
        return {
            'error': 'team does not exist'
        }, 404
    if not data.get('user_id'):
        return {'error': 'Invalid user id'}, 400
    u = ObjectId(data.get('user_id'))
    if u not in i.members:
        return {
            'error': 'members not in team'
        }, 400
    if u==i.leader_id:
        return {
            'error': 'leader cannot be removed'
        }, 400
    i.members.remove(u)
    i.size-=1
    i.save()
    
    return {
        'message': 'member removed',
        'id': str(i.id),
        'team_name':i.team_name,
        "leader_id":str(i.leader_id),
        "members":[str(j) for j in i.members],
        'size':i.size
    }, 200

def delete_team(team_id):
    i=Team.objects(id=ObjectId(team_id)).first()
    if not i:
        return {
            'error': 'team does not exist'
        }, 404
    i.delete()
    return {
        'message': 'team deleted'
    }, 200

def rename_name(data,team_id):
    i=Team.objects(id=ObjectId(team_id)).first()
    if not i:
        return{
            'error': 'team does not exist'
        }, 404
    if not data.get('team_name'):
        return {
            'error':'pls give valid name'
        }, 400
    exist = Team.objects(team_name=data.get('team_name')).first()
    if exist and exist.id != i.id:
        return {'error': 'team name already exists'}, 400
    i.team_name = data.get('team_name')
    i.save()
    return {
        'message':'team name updated successfully',
        'id': str(i.id),
        'team_name':i.team_name,
        "leader_id":str(i.leader_id),
        "members":[str(j) for j in i.members],
        'size':i.size
    }, 200

def get_user_teams(user_id):
    i=User.objects(id=ObjectId(user_id)).first()
    if not i:
        return {
            'error': 'invalid user id'
        }, 400
    t=Team.objects()
    if t.count()==0:
        return [], 200
    result=[]
    for j in t:
        if i.id in j.members:
            result.append({
                    'id': str(j.id),
                    'team_name':j.team_name,
                    'members': [str(m) for m in j.members],
                    'size': j.size
                })
    return result, 200
