from app.extensions import db
from app.models.summary import Summary

class SummaryRepository:
    @staticmethod
    def create(summary):
        try:
            db.session.add(summary)
            db.session.commit()
            return summary
        except Exception:
            db.session.rollback()
            raise
        # db.session.add(summary)
        # db.session.commit()
        # return summary

    @staticmethod
    def get_by_paper_id(paper_id):
        return Summary.query.filter_by(paper_id=paper_id).first()

    @staticmethod
    def update(summary):
        db.session.commit()
        return summary