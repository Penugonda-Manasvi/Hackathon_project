from models.registration_model import Registration
from models.team_model import Team
from models.hackathon_model import Hackathon
from bson import ObjectId

def register_team(data,team_id, hackathon_id):
    t=Team.objects(id=ObjectId(team_id)).first()
    h=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not h:
        return {
            'error': 'Invalid hackathon id'
        }, 400
    if not t:
        return {
            'error': 'Invalid team id'
        }, 400
    exist=Registration.objects(
        team_id=ObjectId(team_id),
        hackathon_id=ObjectId(hackathon_id)
        ).first()
    if exist:
        return {
            'error': 'Team already registered'
        }, 400
    if not data.get('idea'):
        return {
            'error': "missing required fields"
        }, 400
    r=Registration(
        team_id=ObjectId(team_id),
        hackathon_id=ObjectId(hackathon_id),
        idea=data.get('idea'),
        status="pending"
    )
    r.save()
    return {
        'message': 'Team registered successfully'
    }, 201

def get_all_registrations_hackathon(hackathon_id):
    h=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not h:
        return {
            'error': 'Invalid hackathon id'
        }, 400
    r=Registration.objects(hackathon_id=ObjectId(hackathon_id))
    if r.count()==0:
        return [],200
    result=[]
    for i in r:

        team = Team.objects(
            id=i.team_id
        ).first()

        result.append({

            'id': str(i.id),

            'hackathon_id':
            str(i.hackathon_id),

            'team_id':
            str(i.team_id),

            'team_name':
            team.team_name
            if team else "Unknown Team",

            'idea':
            i.idea,

            'status':
            i.status

        })
    return result,200

def get_all_registrations_team(team_id):
    t=Team.objects(id=ObjectId(team_id)).first()
    if not t:
        return {
            'error': 'Invalid team id'
        }, 400
    r=Registration.objects(team_id=ObjectId(team_id))
    if r.count()==0:
        return [],200
    result=[]
    for i in r:

        team = Team.objects(
            id=i.team_id
        ).first()

        result.append({

            'id': str(i.id),

            'hackathon_id':
            str(i.hackathon_id),

            'team_id':
            str(i.team_id),

            'team_name':
            team.team_name
            if team else "Unknown Team",

            'idea':
            i.idea,

            'status':
            i.status

        })
    return result,200

def get_registration(registration_id):
    r=Registration.objects(id=ObjectId(registration_id)).first()
    if not r:
        return {
            'error':'Invalid registration id'
        }, 404
    return {
        'id': str(r.id),
        'team_id':str(r.team_id),
        'hackathon_id':str(r.hackathon_id),
        'idea':r.idea,
        'status':r.status
    },200

def update_registration_status(data,registration_id):
    r=Registration.objects(id=ObjectId(registration_id)).first()
    if not r:
        return {
            'error':'Invalid registration id'
        }, 404
    
    if not data.get('status') or data.get('status').lower() not in ['approved', 'rejected']:
        return {
            'error':'invalid status'
        }, 400
    r.status=data.get('status').lower()
    r.save()
    return {
        'message':'status updated',
        'id': str(r.id),
        'team_id':str(r.team_id),
        'hackathon_id':str(r.hackathon_id),
        'idea':r.idea,
        'status':r.status
    }, 200

def delete_registration(registration_id):
    r=Registration.objects(id=ObjectId(registration_id)).first()
    if not r:
        return {
            'error':'Invalid registration id'
        }, 404
    r.delete()
    return {
        'message':'registration deleted successfully'
    },200