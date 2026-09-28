from app import db
from flask_login import UserMixin
from datetime import datetime
import uuid
from app.extensions import db, bcrypt
from app.models.base_model import BaseModel

class User(UserMixin, BaseModel):
    __tablename__ = 'users'

    full_name= db.Column(db.String(120), nullable=False)
    email= db.Column(db.String(255), unique=True, nullable=False, index=True)
    username= db.Column(db.String(80), unique=True, nullable=True, index=True)
    password_hash= db.Column(db.String(255), nullable=False)
    profile_picture= db.Column(db.String(255), nullable=True)
    is_active= db.Column(db.Boolean, default=False)
    is_verified = db.Column(db.Boolean, default=False)

    papers= db.relationship("Paper", backref="Owner", lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f'<User {self.email}>'
    

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)