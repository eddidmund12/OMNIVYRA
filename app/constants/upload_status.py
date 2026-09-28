from enum import Enum

class UploadStatus(Enum):
    UPLOADED="uploaded"
    PROCESSING="processing"
    READY="ready"
    FAILED="failed"