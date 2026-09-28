from app.extensions import db
from app.models.base_model import BaseModel

class Summary(BaseModel):
    __tablename__ = "summaries"

    paper_id= db.Column(db.UUID(as_uuid=True), db.ForeignKey("papers.id"), nullable=False, unique=True)
    content= db.Column(db.Text, nullable=False)
    model=db.Column(db.String(100), nullable=False)
    paper=db.relationship("Paper", backref=db.backref("summary", uselist=False, lazy=True))