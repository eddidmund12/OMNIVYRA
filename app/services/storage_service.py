from flask import current_app
import app.extensions as extensions
from app.utils.file_utils import (allowed_file, generate_unique_filename)

class StorageService:
    @staticmethod
    def upload_pdf(file, user_id):
        if not file:
            return False, "No file provided", None
        if not allowed_file(file.filename):
            return False, "Only PDF files are allowed.", None
        
        unique_filename= generate_unique_filename(file.filename)
        storage_path= f"{user_id}/{unique_filename}"
        file_bytes= file.read()
        print(len(file_bytes))
        try:
            response = extensions.supabase.storage.from_(current_app.config["SUPABASE_BUCKET"]).upload(
                path=storage_path,
                file=file_bytes,
                file_options={"content-type": "application/pdf"}
            )
            return True, "File uploaded successfully", {
                "storage_path": storage_path, "file_name": unique_filename,
                "file_size": len(file_bytes), "file_bytes": file_bytes
            }
        except Exception as e:
            return False, str(e), None
        

        