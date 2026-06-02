from flask import Blueprint, request, jsonify
from services.registration_service import register_team,get_all_registrations_hackathon,get_all_registrations_team,get_registration,update_registration_status,delete_registration

registration_bp=Blueprint('registration',__name__)
@registration_bp.route('/register/<team_id>/<hackathon_id>',methods=['POST'])
def register(team_id, hackathon_id):
    response,status=register_team(
        request.json,
        team_id,
        hackathon_id
    )
    return jsonify(response), status

@registration_bp.route('/get-all/<hackathon_id>',methods=['GET'])
def get_all_register_hack(hackathon_id):
    response,status=get_all_registrations_hackathon( hackathon_id)
    return jsonify(response), status

@registration_bp.route('/get_all_register/<team_id>',methods=['GET'])
def get_all_register_team(team_id):
    response,status=get_all_registrations_team(team_id)
    return jsonify(response), status


@registration_bp.route('/get-register/<registration_id>',methods=['GET'])
def get_register(registration_id):
    response,status=get_registration(registration_id)
    return jsonify(response), status


@registration_bp.route('/update-register/<registration_id>',methods=['PUT'])
def update_register(registration_id):
    response,status=update_registration_status(request.json,registration_id)
    return jsonify(response), status


@registration_bp.route('/delete-register/<registration_id>',methods=['DELETE'])
def delete_register(registration_id):
    response,status=delete_registration(registration_id)
    return jsonify(response), status