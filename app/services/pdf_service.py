import fitz


class PDFService:
    @staticmethod
    def extract_text(file_bytes):
        document = fitz.open(stream=file_bytes, filetype="pdf")
        text= ""
        for page in document:
            text += page.get_text()
        document.close()
        return text