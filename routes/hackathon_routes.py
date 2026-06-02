from flask import Blueprint, request, jsonify
from services.hackathon_service import create_hackathon,get_all_hackathons,get_hackathon,update_hackathon,delete_hackathon, get_upcoming_hackathons, get_active_hackathons

hackathon_bp = Blueprint('hackathon', __name__)

@hackathon_bp.route('/create-hackathon', methods=['POST'])

def create_hack():
    response,status=create_hackathon(request.json)
    return jsonify(response), status

@hackathon_bp.route('/get-hackathon/<hackathon_id>', methods=['GET'])
def get_hack(hackathon_id):
    response,status=get_hackathon(hackathon_id)
    return jsonify(response), status

@hackathon_bp.route('/get-all-hackathon', methods=['GET'])
def get_all_hack():
    response,status=get_all_hackathons()
    return jsonify(response), status

@hackathon_bp.route('/update-hackathon/<hackathon_id>', methods=['PUT'])
def update_hack(hackathon_id):
    response,status=update_hackathon(hackathon_id,request.json)
    return jsonify(response), status

@hackathon_bp.route('/delete-hackathon/<hackathon_id>', methods=['DELETE'])
def delete_hack(hackathon_id):
    response,status=delete_hackathon(hackathon_id)
    return jsonify(response), status

@hackathon_bp.route('/active-hackathons', methods=['GET'])
def active_hacks():
    response, status = get_active_hackathons()
    return jsonify(response), status


@hackathon_bp.route('/upcoming-hackathons', methods=['GET'])
def upcoming_hacks():
    response, status = get_upcoming_hackathons()
    return jsonify(response), status
