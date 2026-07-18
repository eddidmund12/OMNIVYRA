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
        
