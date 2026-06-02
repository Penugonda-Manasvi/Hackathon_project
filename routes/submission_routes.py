from flask import Blueprint, request, jsonify
from services.submission_service import (
    submit_solution,
    get_all_submissions,
    get_all_submissions_team,
    get_all_submissions_hackathon,
    get_all_submissions_problem,
    get_submission,
    update_submission,
    delete_submission
)

submission_bp = Blueprint('submission', __name__)

@submission_bp.route('/submit-project/<team_id>/<hackathon_id>/<problem_id>', methods=['POST'])
def submit_sol(team_id,hackathon_id,problem_id):
    response,status=submit_solution(
        request.json,
        team_id,
        hackathon_id,
        problem_id
    )
    return jsonify(response), status

@submission_bp.route('/get-all-project/<team_id>', methods=['GET'])
def get_all_sub_team(team_id):
    response,status=get_all_submissions_team(
        team_id
    )
    return jsonify(response), status
@submission_bp.route('/get-all-submissions',methods=['GET'])
def get_all_subs():
    response,status = get_all_submissions()
    return jsonify(response), status

@submission_bp.route('/get-all-submission/<hackathon_id>', methods=['GET'])
def get_all_sub_hack(hackathon_id):
    response,status=get_all_submissions_hackathon(
        hackathon_id
    )
    return jsonify(response), status

@submission_bp.route('/get-all-sub-problem/<problem_id>', methods=['GET'])
def get_all_sub_problem(problem_id):
    response,status=get_all_submissions_problem(
        problem_id
    )
    return jsonify(response), status

@submission_bp.route('/get-submission/<submission_id>', methods=['GET'])
def get_sub(submission_id):
    response,status=get_submission(
        submission_id
    )
    return jsonify(response), status

@submission_bp.route('/update-sub/<submission_id>', methods=['PUT'])
def update_sub(submission_id):
    response,status=update_submission(
       request.json,
       submission_id
    )
    return jsonify(response), status

@submission_bp.route('/delete-sub/<submission_id>', methods=['DELETE'])
def delete_sub(submission_id):
    response,status=delete_submission(
       submission_id
    )
    return jsonify(response), status
