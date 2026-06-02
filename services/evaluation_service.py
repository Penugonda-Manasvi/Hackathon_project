from models.evaluation_model import Evaluation
from models.submission_model import Submission
from models.user_model import User
from bson import ObjectId
from datetime import datetime

def evaluate_submission(data,submission_id, judge_id):
    s=Submission.objects(id=ObjectId(submission_id)).first()
    if not s:
        return {
            'error': 'Invalid submission id'
        }, 404
    j=User.objects(id=ObjectId(judge_id)).first()
    if not j or j.role.lower()!='judge':
        return {
            'error': 'Invalid judge id'
        }, 404
    exist=Evaluation.objects(submission_id=ObjectId(submission_id), judge_id=ObjectId(judge_id)).first()
    if exist:
        return {
            'error':'Already evaluated!'
        }, 400

    required_fields = [
    'innovation_score',
    'technical_score',
    'uiux_score',
    'presentation_score',
    'feedback'
    ]

    for field in required_fields:
        if data.get(field) is None:
            return {
                'error': f'{field} is required'
            }, 400
    e=Evaluation(
        submission_id=ObjectId(submission_id),
        judge_id=ObjectId(judge_id),
        innovation_score=data.get('innovation_score'),
        technical_score=data.get('technical_score'),
        uiux_score=data.get('uiux_score'),
        presentation_score=data.get('presentation_score'),
        total_score=data.get('innovation_score')+data.get('technical_score')+data.get('uiux_score')+data.get('presentation_score'),
        feedback=data.get('feedback')
    )
    e.save()
    s.status = 'evaluated'
    evaluations = Evaluation.objects(submission_id=s.id)
    c=evaluations.count()
    avg = sum(ev.total_score for ev in evaluations) / c if c>0 else 0
    s.score = avg
    s.save()
    return {
        'message':'Evaluation successfull'
    }, 201

def get_submission_evaluations(submission_id):
    e=Evaluation.objects(submission_id=ObjectId(submission_id))
    if e.count()==0:
        return [], 200
    result=[]
    for i in e:
        result.append({
            'judge_id': str(i.judge_id),
            'innovation_score':i.innovation_score,
            'technical_score': i.technical_score,
            'uiux_score': i.uiux_score,
            'presentation_score': i.presentation_score,
            'total_score':i.total_score,
            'feedback': i.feedback
        })
    return result, 200
    
def update_evaluation(data,evaluation_id, judge_id, submission_id):
    e=Evaluation.objects(id=ObjectId(evaluation_id)).first()
    if not e:
        return {
            'error': 'Invalid evaluation id'
        }, 404
    if ObjectId(submission_id) != e.submission_id or ObjectId(judge_id) != e.judge_id:
        return {
            'error': 'Access denied'
        }, 403

    innovation = data.get('innovation_score', e.innovation_score)
    technical = data.get('technical_score', e.technical_score)
    uiux = data.get('uiux_score', e.uiux_score)
    presentation = data.get('presentation_score', e.presentation_score)
    e.innovation_score = innovation
    e.technical_score = technical
    e.uiux_score = uiux
    e.presentation_score = presentation
    e.total_score = innovation + technical + uiux + presentation
    e.feedback=data.get('feedback', e.feedback)
    e.save()
    evaluations = Evaluation.objects(submission_id=e.submission_id)
    s = Submission.objects(id=e.submission_id).first()
    c=evaluations.count()
    avg = sum(ev.total_score for ev in evaluations) / c if c>0 else 0
    s.score = avg
    s.save()
    return {
        'message':'Evaluation updated successfully',
        'judge_id': str(e.judge_id),
        'innovation_score':e.innovation_score,
        'technical_score': e.technical_score,
        'uiux_score': e.uiux_score,
        'presentation_score': e.presentation_score,
        'total_score':e.total_score,
        'feedback': e.feedback
    }, 200

def delete_evaluation(evaluation_id):
    e=Evaluation.objects(id=ObjectId(evaluation_id)).first()
    if not e:
        return {
            'error': 'Invalid evaluation id'
        }, 404
    sub_id = e.submission_id
    e.delete()
    evaluations = Evaluation.objects(submission_id=sub_id)
    if evaluations.count() > 0:
        avg = sum(ev.total_score for ev in evaluations) / evaluations.count()
    else:
        avg = 0
    s = Submission.objects(id=sub_id).first()
    s.score = avg
    s.save()
    return {
        'message':'Evaluation deleted successfully'
    }, 200