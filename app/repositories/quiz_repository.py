from app.extensions import db
from app.models.quiz import Quiz

class QuizRepository:

    @staticmethod
    def bulk_create(quizzes):
        db.session.commit()
        return quizzes

    @staticmethod
    def get_by_paper_id(paper_id):
        return Quiz.query.filter_by(paper_id=paper_id).all()