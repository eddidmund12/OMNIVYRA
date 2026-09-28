from datetime import datetime
import uuid

from app.extensions import db

class BaseModel(db.Model):
    __abstract__ = True

    id= db.Column(db.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = db.Column(db.DateTime, default= datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default= datetime.utcnow, onupdate= datetime.utcnow, nullable=False)

    def save(self):
        db.session.add(self)
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def to_dict(self):
        data ={}
        for column in self.__table__.columns:
            value = getattr(self, column.name)
            if isinstance(value, uuid.UUID):
                value=str(value)
            if isinstance(value, datetime):
                value = value.isoformat()
            data[column.name] = value
        return data