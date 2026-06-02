from flask import Blueprint, request, jsonify
from services.hackathon_service import (
    add_problem,
    get_all_problems,
    get_problem,
    update_problem,
    delete_problem
)

problem_bp = Blueprint('problem', __name__)

@problem_bp.route('/add-problem/<hackathon_id>', methods=['POST'])
def create_problem(hackathon_id):
    response, status = add_problem(
        hackathon_id,
        request.json
    )
    return jsonify(response), status


# Get All Problems of a Hackathon
@problem_bp.route('/problems/<hackathon_id>', methods=['GET'])
def get_problems(hackathon_id):
    response, status = get_all_problems(
        hackathon_id
    )
    return jsonify(response), status

@problem_bp.route('/problem/<hackathon_id>/<problem_id>', methods=['GET'])
def get_single_problem(hackathon_id, problem_id):
    response, status = get_problem(
        hackathon_id,
        problem_id
    )
    return jsonify(response), status

@problem_bp.route('/update-problem/<hackathon_id>/<problem_id>', methods=['PUT'])
def update_single_problem(hackathon_id, problem_id):
    response, status = update_problem(
        hackathon_id,
        problem_id,
        request.json
    )
    return jsonify(response), status


@problem_bp.route('/delete-problem/<hackathon_id>/<problem_id>', methods=['DELETE'])
def delete_single_problem(hackathon_id, problem_id):
    response, status = delete_problem(
        hackathon_id,
        problem_id
    )
    return jsonify(response), status