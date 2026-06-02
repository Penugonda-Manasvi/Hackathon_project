from flask import Blueprint, request, jsonify
from services.team_service import (
    create_team,
    get_all_teams,
    get_team,
    add_member,
    remove_member,
    delete_team,
    rename_name,
    get_user_teams
)

team_bp = Blueprint('team', __name__)

@team_bp.route('/create-team', methods=['POST'])
def create():
    response, status = create_team(request.json)
    return jsonify(response), status

@team_bp.route('/get-all-teams', methods=['GET'])
def get_all():
    response, status = get_all_teams()
    return jsonify(response), status

@team_bp.route('/get-team/<team_id>', methods=['GET'])
def get(team_id):
    response, status = get_team(team_id)
    return jsonify(response), status

@team_bp.route('/add-member/<team_id>', methods=['PUT'])
def add(team_id):
    response, status = add_member(request.json, team_id)
    return jsonify(response), status

@team_bp.route('/remove-member/<team_id>', methods=['PUT'])
def remove(team_id):
    response, status = remove_member(request.json, team_id)
    return jsonify(response), status

@team_bp.route('/rename-team/<team_id>', methods=['PUT'])
def rename(team_id):
    response, status = rename_name(request.json, team_id)
    return jsonify(response), status

@team_bp.route('/delete-team/<team_id>', methods=['DELETE'])
def delete(team_id):
    response, status = delete_team(team_id)
    return jsonify(response), status

@team_bp.route('/get-user-teams/<user_id>', methods=['GET'])
def get_user(user_id):
    response, status = get_user_teams(user_id)
    return jsonify(response), status