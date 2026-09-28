from app.extensions import db
from app.models.paper import Paper

class PaperRepository:
    @staticmethod
    def create(paper):
        db.session.add(paper)
        db.session.commit()
        return paper
    
    @staticmethod
    def get_by_user(user_id):
        return Paper.query.filter_by(user_id=user_id).order_by(Paper.created_at.desc()).all()
    
    @staticmethod
    def get_by_id(paper_id):
        return Paper.query.filter_by(id=paper_id).first()
    