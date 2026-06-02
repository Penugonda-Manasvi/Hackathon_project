from models.submission_model import Submission
from models.leaderboard_model import Leaderboard
from flask import jsonify, request
from bson import ObjectId
from datetime import datetime

def get_leaderboard(hackathon_id):
    s = Submission.objects(hackathon_id=ObjectId(hackathon_id)).order_by('-score')
    if s.count() == 0:
        return jsonify([]), 200
    result = []
    rank = 1
    position = 1
    prev_score = None
    seen = set()
    for i in s:
        if str(i.team_id) in seen:
            continue
        seen.add(str(i.team_id))
        if prev_score is not None and i.score < prev_score:
            rank = position
        result.append({
            "rank": rank,
            "team_id": str(i.team_id),
            "problem_id": str(i.problem_id),
            "score": i.score
        })
        prev_score = i.score
        position += 1
    return jsonify(result), 200

def generate_leaderboard(hackathon_id):
    s = Submission.objects(
        hackathon_id=ObjectId(hackathon_id)
    ).order_by('-score')
    Leaderboard.objects(hackathon_id=ObjectId(hackathon_id)).delete()
    rank = 1
    position = 1
    prev_score = None
    seen = set()
    for i in s:
        if str(i.team_id) in seen:
            continue
        seen.add(str(i.team_id))
        if prev_score is not None and i.score < prev_score:
            rank = position
        Leaderboard(
            team_id=i.team_id,
            hackathon_id=ObjectId(hackathon_id),
            total_score=i.score,
            rank=rank,
            position=position
        ).save()
        prev_score = i.score
        position += 1

    return jsonify({'message': 'leaderboard generated'}), 200

def update_leaderboard(hackathon_id):
    return generate_leaderboard(hackathon_id)

def get_team_rank(team_id, hackathon_id):
    l = Leaderboard.objects(
        team_id=ObjectId(team_id),
        hackathon_id=ObjectId(hackathon_id)
    ).first()

    if not l:
        return jsonify({'error': 'not found'}), 404

    return jsonify({
        'team_id': str(l.team_id),
        'rank': l.rank,
        'position': l.position,
        'score': l.total_score
    }), 200

def get_top_teams(hackathon_id, limit):
    teams = Leaderboard.objects(
        hackathon_id=ObjectId(hackathon_id)
    ).order_by('rank')[:int(limit)]

    result = []
    for t in teams:
        result.append({
            'team_id': str(t.team_id),
            'rank': t.rank,
            'score': t.total_score
        })

    return jsonify(result), 200