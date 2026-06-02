from models.hackathon_model import Hackathon
from models.problem_model import Problem
from datetime import datetime
from bson import ObjectId

def create_hackathon(data):
    if not data.get('title') or not data.get('theme') or not data.get('start_date') or not data.get('end_date'):
        return {
            'error' : 'missing required data'
        }, 400
    sd=datetime.strptime(data.get('start_date'), "%Y-%m-%d")
    ed=datetime.strptime(data.get('end_date'), "%Y-%m-%d")
    if sd>=ed:
        return {
            'error': 'Start date must be before end date'
        }, 400
    h=Hackathon(
        title=data.get('title'),
        theme=data.get('theme'),
        start_date=sd,
        end_date=ed
    )
    h.save()
    return {
        'message': 'hackathon created'
    }, 201

def get_all_hackathons():
    hackathons=Hackathon.objects()
    if hackathons.count()==0:
        return [], 200
    result=[]
    for i in hackathons:
        result.append({
            'id': str(i.id),
            'title':i.title,
            'theme':i.theme,
            'start_date': i.start_date.strftime("%Y-%m-%d"),
        'end_date': i.end_date.strftime("%Y-%m-%d")
        })
    return result, 200

def get_hackathon(hackathon_id):
    i=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not i:
        return {
            'error': 'hackathon does not exist'
        }, 404
    return {
        'id': str(i.id),
        'title':i.title,
        'theme':i.theme,
        'start_date': i.start_date.strftime("%Y-%m-%d"),
        'end_date': i.end_date.strftime("%Y-%m-%d")
    }, 200

def update_hackathon(hackathon_id,data):
    i=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not i:
        return {
            'error': 'hackathon does not exist'
        }, 404
    
    i.title=data.get('title', i.title)
    i.theme=data.get('theme', i.theme)
    sd = datetime.strptime(data.get('start_date'), "%Y-%m-%d") if data.get('start_date') else i.start_date
    ed = datetime.strptime(data.get('end_date'), "%Y-%m-%d") if data.get('end_date') else i.end_date
    if sd > ed:
        return {'error': 'Start date must be before end date'}, 400
    i.start_date = sd
    i.end_date = ed
    i.updated_at=datetime.utcnow()
    i.save()
    return {
        'message':'Data updated successfully',
        'id': str(i.id),
        'title':i.title,
        'theme':i.theme,
        'start_date': i.start_date.strftime("%Y-%m-%d"),
        'end_date': i.end_date.strftime("%Y-%m-%d")  
    }, 200

def delete_hackathon(hackathon_id):
    i=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not i:
        return {
            'error': 'hackathon does not exist'
        }, 404
    i.delete()
    return {
        'message': 'Hackathon deleted successfully'
    }, 200

def add_problem(hackathon_id,data):
    h=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not h:
        return {
            'error': 'Hackathon does not exist'
        }, 404
    if not data.get('title') or not data.get('difficulty') or not data.get('description') or not data.get('domain'):
        return {
            'error': 'missing required fields'
        }, 400
    p=Problem(
        hackathon_id=ObjectId(hackathon_id),
        title=data.get('title'),
        difficulty=data.get('difficulty'),
        description=data.get('description'),
        domain=data.get('domain')
    )
    p.save()
    return {
        'message': 'Problem added successfully',
    }, 201

def get_all_problems(hackathon_id):
    h=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    if not h:
        return {
            'error': 'Invalid Hackathon id'
        }, 404
    problems=Problem.objects(hackathon_id=ObjectId(hackathon_id))
    if problems.count()==0:
        return [], 200
    result=[]
    for i in problems:
        result.append({
            'id': str(i.id),
            'hackathon_id': str(i.hackathon_id),
            'title': i.title,
            'difficulty': i.difficulty, 
            'description': i.description,
            'domain': i.domain
        })
    return result, 200

def get_problem(hackathon_id, problem_id):
    i=Problem.objects(hackathon_id=ObjectId(hackathon_id), id=ObjectId(problem_id)).first()
    if not i:
        return {
            'error': 'Problem does not exist'
        }, 404
    return {
        'id': str(i.id),
        'hackathon_id': str(i.hackathon_id),
        'title': i.title,
        'difficulty': i.difficulty, 
        'description': i.description,
        'domain': i.domain
    }, 200

def update_problem(hackathon_id, problem_id,data):
    i=Problem.objects(hackathon_id=ObjectId(hackathon_id), id=ObjectId(problem_id)).first()
    if not i:
        return {
            'error': 'Problem does not exist'
        }, 404
   
    i.title=data.get('title', i.title)
    i.difficulty=data.get('difficulty', i.difficulty)
    i.description=data.get('description', i.description)
    i.domain=data.get('domain', i.domain)
    i.save()
    return {
        'message': 'data updated successfully',
        'id': str(i.id),
        'hackathon_id': str(i.hackathon_id),
        'title': i.title,
        'difficulty': i.difficulty, 
        'description': i.description,
        'domain': i.domain
    }, 200

def delete_problem(hackathon_id, problem_id):
    i=Problem.objects(hackathon_id=ObjectId(hackathon_id), id=ObjectId(problem_id)).first()
    if not i:
        return {
            'error': 'Problem does not exist'
        }, 404
    i.delete()
    return {
        'message': 'Problem deleted successfully'
    }, 200

def get_active_hackathons():
    h=Hackathon.objects()
    if h.count()==0:
        return [],200
    d=datetime.utcnow().date()
    result=[]
    for i in h:
        if i.start_date.date()<=d<=i.end_date.date():
            result.append({
                'id': str(i.id),
                'title':i.title,
                'theme':i.theme,
                'start_date': i.start_date.strftime("%Y-%m-%d"),
                'end_date': i.end_date.strftime("%Y-%m-%d")
            })
    return result, 200

def get_upcoming_hackathons():
    h=Hackathon.objects()
    if h.count()==0:
        return [],200
    d=datetime.utcnow().date()
    result=[]
    for i in h:
        if i.start_date.date()>d:
            result.append({
                'id': str(i.id),
                'title':i.title,
                'theme':i.theme,
                'start_date': i.start_date.strftime("%Y-%m-%d"),
                'end_date': i.end_date.strftime("%Y-%m-%d")
            })
    return result, 200