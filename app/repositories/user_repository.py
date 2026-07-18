from app.extensions import db
from app.models.user import User

class UserRepository:

    @staticmethod
    def create(user: User):
        db.session.add(user)
        db.session.commit()
        return user
    
    @staticmethod
    def get_by_email(email: str):
        return User.query.filter_by(email=email).first()
    
    @staticmethod
    def get_by_username(username: str):
        return User.query.filter_by(username=username).first()
    
    @staticmethod
    def get_by_id(user_id):
        return User.query.filter_by(id=user_id).first()
    
    @staticmethod
    def update():
        db.session.commit()

    @staticmethod
    def delete(user: User):
        db.session.delete(user)
        db.session.commit()

        