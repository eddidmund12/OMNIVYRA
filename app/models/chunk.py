from app.extensions import db
from app.models.base_model import BaseModel

class Chunk(BaseModel):
    __tablename__ = "chunks"

    paper_id= db.Column(db.UUID(as_uuid=True), db.ForeignKey("papers.id"), nullable=False, index=True)
    chunk_index= db.Column(db.Integer, nullable=False)
    content= db.Column(db.Text, nullable=False)
    paper = db.relationship("Paper", backref=db.backref("chunks", lazy=True, cascade="all, delete-orphan"))