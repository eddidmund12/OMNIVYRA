from email_validator import validate_email, EmailNotValidError

from app.models.user import User
from app.repositories.user_repository import UserRepository

class AuthService:

    @staticmethod
    def register(data):
        pass

        required= ["full_name", "username", "email", "password"]
        for field in required:
            if not data.get(field):
                return False, f"{field} is required", None, 400
            try:
                email=validate_email(data["email"]).normalized
            except EmailNotValidError as e:
                return False, str(e), None, 400
            
            if UserRepository.get_by_email(email):
                return False, "Email already exists", None, 409
            
            if UserRepository.get_by_username(data["username"]):
                return False, "Username already exists", None, 409 
            
            user= User(
                full_name=data["full_name"],
                username=data["username"],
                email=email
            )
            user.set_password(
                data["password"]
            )

            UserRepository.create(user)
            return True, "Account created successfully", user, 201


    @staticmethod
    def login(data):
        required =["email", "password"]
        for field in required:
            if not data.get(field):
                return False, f"{field} is required", None, 400
        
        user=UserRepository.get_by_email(data["email"])
        if not user:
            return False, "inavalid email or password", None, 401
        
        if not user.check_password(data["password"]):
            return False, "Invalid email or password", None, 401
        
        from flask_jwt_extended import (create_access_token, create_refresh_token)
        access_token = create_access_token(
            identity= str(user.id)
        )
        refresh_token= create_refresh_token(
            identity= str(user.id)
        )
        return True, "Login successful.", {
            "user": user,
            "access_token": access_token,
            "refresh_token": refresh_token
        }, 200
    
