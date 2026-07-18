from app import db
from flask_login import UserMixin
from datetime import datetime
import uuid
from app.extensions import db, bcrypt

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id= db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    full_name= db.Column(db.String(120), nullable=False)
    email= db.Column(db.String(255), unique=True, nullable=False, index=True)
    username= db.Column(db.String(80), unique=True, nullable=True, index=True)
    password_hash= db.Column(db.String(255), nullable=False)
    profile_picture= db.Column(db.String(255), nullable=True)
    is_active= db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default= datetime.utcnow)
    updated_at = db.Column(db.DateTime, default= datetime.utcnow, onupdate= datetime.utcnow)

    def __repr__(self):
        return f'<User {self.email}>'
    

    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)