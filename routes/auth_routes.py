from flask import Blueprint,request,jsonify
from services.auth_service import register,login

auth_bp=Blueprint('auth',__name__)
@auth_bp.route('/register',methods=['POST'])
def register_user():
    response,status =register(request.json)
    return jsonify(response),status

@auth_bp.route('/login',methods=['POST'])
def login_user():
    response,status=login(request.json)
    return jsonify(response),status
    