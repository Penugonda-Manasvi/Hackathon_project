from flask import Blueprint, request, jsonify
from services.user_service import (
    get_all_users,
    get_user,
    update_user,
    deactivate_user,
    delete_user
)

user_bp = Blueprint('user', __name__)

@user_bp.route('/get-all-users', methods=['GET'])
def get_all():
    response, status = get_all_users()
    return jsonify(response), status

@user_bp.route('/get-user/<user_id>', methods=['GET'])
def get(user_id):
    response, status = get_user(user_id)
    return jsonify(response), status

@user_bp.route('/update-user/<user_id>', methods=['PUT'])
def update(user_id):
    response, status = update_user(
        request.json,
        user_id
    )
    return jsonify(response), status

@user_bp.route('/deactivate-user/<user_id>', methods=['PUT'])
def deactivate(user_id):
    response, status = deactivate_user(user_id)
    return jsonify(response), status

@user_bp.route('/delete-user/<user_id>', methods=['DELETE'])
def delete(user_id):
    response, status = delete_user(user_id)
    return jsonify(response), status