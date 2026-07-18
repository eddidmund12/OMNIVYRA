from flask import Blueprint, request

from app.services.auth_service import AuthService
from app.utils.api_response import (
    success_respone,
    error_response
)

auth_bp= Blueprint("auth", __name__, url_prefix="/api/v1/auth")

@auth_bp.post("/register")
def register():
    data= request.get_json()
    success, message, user, status = AuthService.register(data)

    if not success:
        return error_response(
            message=message,
            status_code= status
        )
    return success_respone(
        message=message, data={
            "id": str(user.id),
            "full_name": user.full_name,
            "username": user.username,
            "email": user.email
        }, status_code=status
    )
