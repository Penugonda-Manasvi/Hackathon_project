# middleware/role_middleware.py
from functools import wraps
from flask import request, jsonify
import jwt
from flask import current_app
def role_required(required_role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            token = request.headers.get("Authorization")
            if not token:
                return jsonify({
                    "message": "Token is missing"
                }), 401
            try:
                token = token.split(" ")[1]
                data = jwt.decode(
                    token,
                    current_app.config['SECRET_KEY'],
                    algorithms=["HS256"]
                )
                role = data['role']
                if role != required_role:
                    return jsonify({
                        "message": "Access denied"
                    }), 403
            except Exception:
                return jsonify({
                    "message": "Token is invalid"
                }), 401
            return func(*args, **kwargs)
        return wrapper
    return decorator