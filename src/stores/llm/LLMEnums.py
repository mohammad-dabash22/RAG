from enum import Enum

class LLMEnums(Enum):

    OPENAI = "OPENAI" # same as in env file
    COHERE = "COHERE" # same as in env file


class OpenAIEnums(Enum):
    SYSTEM = "system"
    USER = "user"
    ASSISTANT = "assistant"

class CohereEnums(Enum):
    SYSTEM = "SYSTEM"
    USER = "USER"
    ASSISTANT = "CHATBOT"

    DOCUMENT = "search_document"
    QUERY = "search_query"

class DocumentEnum(Enum):
    DOCUMENT = "document"
    QUERY = "query"