from enum import Enum

class ResponseSignal(Enum):

    FILE_TYPE_NOT_SUPPORTED = "File type not supported"
    FILE_SIZE_EXCEEDS_MAX_SIZE = "File size exceeds the maximum allowed size"
    FILE_UPLOAD_SUCCESS = "File uploaded successfully"
    FILE_VALIDATION_SUCCESS = "File validated successfully"
    FILE_UPLOAD_FAILED = "File upload failed"   
    PROCESSING_FAILED = "Processing failed"
    PROCESSING_SUCCESS = "Processing successful"
    FILE_ID_ERROR = "No File id found with this ID"
    NO_FILES_ERROR = "No files found"
    PROJECT_NOT_FOUND_ERROR = "Project not found"
    INSERT_INTO_VECTORDB_FAILED = "Insert into vector db failed"
    INSERT_INTO_VECTORDB_SUCCESS = "Insert into vector db successful"
    VECTORDB_COLLECTION_RETRIEVED = "Vector db collection retrieved"
    VECTORDB_SEARCH_ERROR = "Vector db search error"
    VECTORDB_SEARCH_SUCCESS = "Vector db search successful"
    RAG_ANSWER_ERROR = "RAG answer error"
    RAG_ANSWER_SUCCESS = "RAG answer successful"