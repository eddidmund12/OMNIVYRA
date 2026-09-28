import uuid
import os

def generate_unique_filename(filename):
    __, extension = os.path.splitext(filename)
    Unique_id=str(uuid.uuid4())
    return f"{Unique_id}{extension}"


def allowed_file(filename):
    __, extensions = os.path.splitext(filename)
    return extensions.lower() == ".pdf"
        