from flask import Blueprint, request

from app.services.auth_service import AuthService
from app.utils.api_response import (
    success_response,
    error_response
)
from flask_jwt_extended import (jwt_required, get_jwt_identity)
from app.repositories.user_repository import UserRepository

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
    return success_response(
        message=message, data={
            "id": str(user.id),
            "full_name": user.full_name,
            "username": user.username,
            "email": user.email
        }, status_code=status
    )

@auth_bp.post("/login")
def login():
    data = request.get_json()
    success, message, payload, status = AuthService.login(data)
    if not success:
        return error_response(
            message=message,
            status_code=status
        )
    user= payload["user"]
    return success_response(
        message=message,
        data= {
            "user": {
                "id": str(user.id),
                "full_name": user.full_name,
                "username": user.username,
                "email": user.email
            },
            "access_token": payload["access_token"],
            "refresh_token": payload["refresh_token"]
        },
        status_code=status
    )

@auth_bp.get("/me")
@jwt_required()
def get_me():
    user_id = get_jwt_identity()
    user = UserRepository.get_by_id(user_id)

    if not user:
        return error_response(
            message="User not found.",
            status_code=404
        )
    return success_response(
        message="Profile retreived successfully!",
        data={
            "id": str(user.id),
            "full_name": user.full_name,
            "username": user.username,
            "email": user.email,
            "is_verified": user.is_verified,
            "created_at": user.created_at.isoformat()
        }
    )
