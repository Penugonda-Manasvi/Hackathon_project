from flask import Blueprint, request, jsonify
from services.evaluation_service import (
    evaluate_submission,
    get_submission_evaluations,
    update_evaluation,
    delete_evaluation
)

evaluation_bp = Blueprint('evaluation', __name__)

@evaluation_bp.route('/evaluate/<submission_id>/<judge_id>', methods=['POST'])
def evaluate_sub(submission_id, judge_id):

    response, status = evaluate_submission(
        request.json,
        submission_id,
        judge_id
        
    )

    return jsonify(response), status

@evaluation_bp.route('/evaluations/<submission_id>', methods=['GET'])
def get_sub(submission_id):

    response, status = get_submission_evaluations(
        submission_id
    )

    return jsonify(response), status


@evaluation_bp.route(
    '/update-evaluation/<evaluation_id>/<judge_id>/<submission_id>',
    methods=['PUT']
)
def update_sub(evaluation_id, judge_id, submission_id):

    response, status = update_evaluation(
        request.json,
        evaluation_id,
        judge_id,
        submission_id
    )

    return jsonify(response), status


@evaluation_bp.route(
    '/delete-evaluation/<evaluation_id>',
    methods=['DELETE']
)
def delete_sub(evaluation_id):

    response, status = delete_evaluation(
        evaluation_id
    )

    return jsonify(response), status