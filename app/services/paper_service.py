from app.models import Paper
from app.repositories.paper_repository import PaperRepository
from app.services.storage_service import StorageService
from app.constants.upload_status import UploadStatus
from app.services.pdf_service import PDFService
from app.services.text_chunk_service import TextChunkService
from app.repositories.chunk_repository import ChunkRepository
from app.models.chunk import Chunk

class PaperService:
    @staticmethod
    def upload(file, user_id):
        success, message, data =StorageService.upload_pdf(file, user_id)
        if not success:
            return False, message, None, 400
        extracted_text= PDFService.extract_text(data["file_bytes"])
        paper = Paper(
            user_id= user_id,
            title=file.filename,
            file_name= data["file_name"],
            storage_path= data["storage_path"],
            file_size= data["file_size"],
            upload_status= UploadStatus.UPLOADED.value,
            extracted_text= extracted_text
        )
        saved_paper= PaperRepository.create(paper)

        chunks= TextChunkService.split(saved_paper.extracted_text)
        chunk_models= []
        for index, chunk_text in enumerate(chunks):
            chunk_models.append(
                Chunk(
                    paper_id = saved_paper.id,
                    chunk_index= index,
                    content= chunk_text
                )
            )
        ChunkRepository.bulk_create(chunk_models)
        print(f"created {len(chunk_models)} chunks")

        return True, "Paper uploaded successfully", saved_paper, 201
    
    
    def get_paper(paper_id):
        paper= PaperRepository.get_by_id(paper_id)
        if not paper:
            return False, "Paper not found", None, 404
        return True, "Paper retrieved successfully", paper, 200