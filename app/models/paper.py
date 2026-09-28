from app.extensions import db
from app.models.base_model import BaseModel
from app.constants.upload_status import UploadStatus

class Paper(BaseModel):
    __tablename__= "papers"

    user_id= db.Column(db.UUID(as_uuid=True),
                       db.ForeignKey("users.id"), nullable=False)
    title= db.Column(db.String(255), nullable=False)
    file_name= db.Column(db.String(255), nullable=False)
    storage_path= db.Column(db.String(500), nullable=False)
    file_size= db.Column(db.Integer, nullable=False)
    page_count= db.Column(db.Integer, nullable=True)
    upload_status= db.Column(db.String(30), default=UploadStatus.UPLOADED.value, nullable=False)
    extracted_text= db.Column(db.Text, nullable=True)
