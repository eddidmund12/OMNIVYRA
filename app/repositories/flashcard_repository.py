from app.extensions import db
from app.models.flashcard import Flashcard

class FlashcardRepository:

    @staticmethod
    def create(flashcard):
        db.session.add(flashcard)
        db.session.commit()
        return flashcard

    @staticmethod
    def bulk_create(flashcards):
        db.session.add_all(flashcards)
        db.session.commit()
        return flashcards

    @staticmethod
    def get_by_paper_id(paper_id):
        return (
            Flashcard.query.filter_by(paper_id=paper_id).all()
        )

    @staticmethod
    def delete_by_paper_id(paper_id):
        Flashcard.query.filter_by(paper_id=paper_id).delete()
        db.session.commit()