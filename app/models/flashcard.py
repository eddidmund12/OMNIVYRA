from app.extensions import db
from app.models.base_model import BaseModel

class Flashcard(BaseModel):
    __tablename__ = "flashcards"

    paper_id = db.Column(db.UUID(as_uuid=True), db.ForeignKey("papers.id"), nullable=False, index=True)
    question= db.Column(db.Text, nullable=False)
    answer= db.Column(db.Text, nullable= False)
    difficulty = db.Column(db.String(20), nullable=False, default="medium")
    paper= db.relationship(
        "Paper", backref=db.backref("flashcards", lazy=True, cascade= "all, delete-orphan")
    )

    def to_dict(self):
            return {
                  "id": str(self.id),
                  "paper_id": str(self.paper_id),
                  "question": self.question,
                  "answer": self.answer,
                  "difficulty": self.difficulty,
                  "created_at": self.created_at.isoformat(),
                  "updated_at": self.updated_at.isoformat()
            }