from flask import Blueprint, jsonify
from services.leaderboard_service import (
    get_leaderboard,
    generate_leaderboard,
    update_leaderboard,
    get_team_rank,
    get_top_teams
)

leaderboard_bp = Blueprint('leaderboard', __name__)

@leaderboard_bp.route('/get-leaderboard/<hackathon_id>', methods=['GET'])
def leaderboard(hackathon_id):
    response, status = get_leaderboard(hackathon_id)
    return response, status


@leaderboard_bp.route('/generate-leaderboard/<hackathon_id>', methods=['POST'])
def generate_board(hackathon_id):
    response, status = generate_leaderboard(hackathon_id)
    return response, status


@leaderboard_bp.route('/update-leaderboard/<hackathon_id>', methods=['PUT'])
def update_board(hackathon_id):
    response, status = update_leaderboard(hackathon_id)
    return response, status


@leaderboard_bp.route('/team-rank/<team_id>/<hackathon_id>', methods=['GET'])
def team_rank(team_id, hackathon_id):
    response, status = get_team_rank(team_id, hackathon_id)
    return response, status


@leaderboard_bp.route('/top-teams/<hackathon_id>/<limit>', methods=['GET'])
def top_teams(hackathon_id, limit):
    response, status = get_top_teams(hackathon_id, limit)
    return response, status