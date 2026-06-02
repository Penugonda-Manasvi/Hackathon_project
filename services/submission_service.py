from models.submission_model import Submission
from models.team_model import Team
from models.hackathon_model import Hackathon
from models.problem_model import Problem
from models.registration_model import Registration
from bson import ObjectId 
from datetime import datetime

def submit_solution(data,team_id, hackathon_id, problem_id):
    t=Team.objects(id=ObjectId(team_id)).first()
    h=Hackathon.objects(id=ObjectId(hackathon_id)).first()
    p=Problem.objects(id=ObjectId(problem_id), hackathon_id=ObjectId(hackathon_id)).first()
    r=Registration.objects(team_id=ObjectId(team_id), hackathon_id=ObjectId(hackathon_id)).first()
    if not t:
        return {
            'error': 'team does not exist'
        }, 404
    if not h:
        return {
            'error': 'hackathon does not exist'
        }, 404
    if not p:
        return {
            'error': 'problem does not exist in this hackathon'
        }, 404
    if not r:
        return {
            'error': 'team did not register for this hackathon'
        }, 404
    exist = Submission.objects(hackathon_id=ObjectId(hackathon_id),team_id=ObjectId(team_id)).first()
    if exist:
        return {'error': 'already submitted'}, 400
    if datetime.utcnow()>h.end_date:
        return {
            'error': 'Deadline finished'
        },400
    if r.status.lower()!='approved':
        return {
            'error': 'team did not qualify'
        }, 403
    
    if not data.get('github_link') or not data.get('demo_link') or not data.get('ppt_link'):
        return {'error': 'missing required fields'}, 400
    s=Submission(
        team_id=ObjectId(team_id),
        problem_id=ObjectId(problem_id),
        hackathon_id=ObjectId(hackathon_id),
        github_link=data.get('github_link'),
        demo_link=data.get('demo_link'),
        ppt_link=data.get('ppt_link'),
        status='submitted'
    )
    s.save()
    return {
        'message': 'Submission successful'
    },201

def get_all_submissions_team(team_id):

    submissions = Submission.objects(
        team_id=ObjectId(team_id)
    )

    if submissions.count() == 0:
        return [], 200

    result = []

    for i in submissions:

        team = Team.objects(
            id=i.team_id
        ).first()

        problem = Problem.objects(
            id=i.problem_id
        ).first()

        result.append({

            'id': str(i.id),

            'team_id': str(i.team_id),

            'team_name':
            team.team_name
            if team else "Unknown Team",

            'problem_id': str(i.problem_id),

            'problem_title':
            problem.title
            if problem else "Unknown Problem",

            'hackathon_id':
            str(i.hackathon_id),

            'github_link':
            i.github_link,

            'demo_link':
            i.demo_link,

            'ppt_link':
            i.ppt_link,

            'status':
            i.status,

            'score':
            i.score

        })

    return result, 200

def get_all_submissions_hackathon(hackathon_id):

    submissions = Submission.objects(
        hackathon_id=ObjectId(hackathon_id)
    )

    if submissions.count() == 0:
        return [], 200

    result = []

    for i in submissions:

        team = Team.objects(
            id=i.team_id
        ).first()

        problem = Problem.objects(
            id=i.problem_id
        ).first()

        result.append({

            'id': str(i.id),

            'team_id': str(i.team_id),

            'team_name':
            team.team_name
            if team else "Unknown Team",

            'problem_id': str(i.problem_id),

            'problem_title':
            problem.title
            if problem else "Unknown Problem",

            'hackathon_id':
            str(i.hackathon_id),

            'github_link':
            i.github_link,

            'demo_link':
            i.demo_link,

            'ppt_link':
            i.ppt_link,

            'status':
            i.status,

            'score':
            i.score

        })

    return result, 200

def get_all_submissions_problem(problem_id):
    t=Submission.objects(problem_id=ObjectId(problem_id))
    if t.count()==0:
        return [], 200
    result=[]
    for i in t:
        result.append({
        'id': str(i.id),
        "team_id":str(i.team_id),
        "problem_id":str(i.problem_id),
        "hackathon_id":str(i.hackathon_id),
        "github_link":i.github_link,
        "demo_link":i.demo_link,
        "ppt_link":i.ppt_link,
        "status":i.status,
        "score": i.score
        })
    return result, 200

def get_submission(submission_id):
    i=Submission.objects(id=ObjectId(submission_id)).first()
    if not i:
        return {
            'error': 'Submission not found'
        }, 404
    return {
        'id': str(i.id),
        "team_id":str(i.team_id),
        "problem_id":str(i.problem_id),
        "hackathon_id":str(i.hackathon_id),
        "github_link":i.github_link,
        "demo_link":i.demo_link,
        "ppt_link":i.ppt_link,
        "status":i.status,
        "score": i.score
    },200
def get_all_submissions():

    submissions = Submission.objects()

    if submissions.count() == 0:
        return [], 200

    result = []

    for i in submissions:

        team = Team.objects(
            id=i.team_id
        ).first()

        problem = Problem.objects(
            id=i.problem_id
        ).first()

        result.append({

            'id': str(i.id),

            'team_id': str(i.team_id),
            'team_name':
            team.team_name
            if team else "Unknown Team",

            'problem_id': str(i.problem_id),
            'problem_title':
            problem.title
            if problem else "Unknown Problem",

            'hackathon_id':
            str(i.hackathon_id),

            'github_link':
            i.github_link,

            'demo_link':
            i.demo_link,

            'ppt_link':
            i.ppt_link,

            'status':
            i.status,

            'score':
            i.score

        })

    return result, 200
def update_submission(data,submission_id):
    i=Submission.objects(id=ObjectId(submission_id)).first()
    if not i:
        return {
            'error': 'Submission not found'
        }, 404
    h = Hackathon.objects(id=i.hackathon_id).first()
    if not h:
        return {'error': 'hackathon not found'}, 404
    if datetime.utcnow()>h.end_date:
        return {
            'error': 'Deadline finished'
        },400
    i.github_link=data.get('github_link',i.github_link)
    i.demo_link=data.get('demo_link', i.demo_link)
    i.ppt_link=data.get('ppt_link', i.ppt_link)
    i.save()
    return {
        'message':'Submission updated'
    },200

def delete_submission(submission_id):
    i=Submission.objects(id=ObjectId(submission_id)).first()
    if not i:
        return {
            'error': 'Submission not found'
        }, 404
    h = Hackathon.objects(id=i.hackathon_id).first()
    if not h:
        return {'error': 'hackathon not found'}, 404
    if datetime.utcnow()>h.end_date:
        return {
            'error': 'Deadline finished'
        },400
    i.delete()
    return {
        'message':'Submission deleted'
    },200