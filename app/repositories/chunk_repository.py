from app.extensions import db
from app.models.chunk import Chunk

class ChunkRepository:
    @staticmethod
    def create(chunk):
        db.session.add(chunk)
        db.session.commit()

    @staticmethod
    def bulk_create(chunks):
        db.session.add_all(chunks)
        db.session.commit()
        return chunks
    
    @staticmethod
    def get_by_paper_id(paper_id):
        return Chunk.query.filter_by(paper_id=paper_id).order_by(Chunk.chunk_index).all()