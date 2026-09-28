from app.extensions import db
from app.models.base_model import BaseModel

class Quiz(BaseModel):
    __tablename__ = "quizzes"

    paper_id=db.Column(db.UUID(as_uuid=True), db.ForeignKey("papers.id"), nullable=False, index=True)
    questions= db.Column(db.Text, nullable=False)
    option_a= db.Column(db.Text, nullable=False)
    option_b= db.Column(db.Text, nullable=False)
    option_c= db.Column(db.Text, nullable=False)
    option_d= db.Column(db.Text, nullable=False)
    correct_answer= db.Column(db.String(1), nullable=False)
    explanation= db.Column(db.Text, nullable=True)
    difficulty= db.Column(db.String, nullable=False, default= "medium")
    paper= db.relationship(
        "Paper",
        backref= db.backref(
            "quizzes", lazy=True, cascade= "all, delete-orphan"
        )
    )    

    def to_dict(self):
        return {
            "id": str(self.id),
            "paper_id": str(self.paper_id),
            "question": self.question,
            "option_a": self.option_a,
            "option_b": self.option_b,
            "option_c": self.option_c,
            "option_d": self.option_d,
            "correct_answer": self.correct_answer,
            "explanation": self.explanation,
            "difficulty": self.difficulty,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }