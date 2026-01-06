from ..LLMInterface import LLMInterface
from ..LLMEnums import GroqEnums, DocumentTypeEnum
import logging
from groq import Groq
from sentence_transformers import SentenceTransformer

class GroqProvider(LLMInterface):
    
    def __init__(self, api_key: str,
                    default_input_max_characters: int=1000,
                    default_output_max_characters: int=1000,
                    default_temperature: float=0.1):

        self.api_key = api_key
        
        self.default_input_max_characters = default_input_max_characters
        self.default_output_max_characters = default_output_max_characters
        self.default_temperature = default_temperature

        self.generation_model_id = None
        
        self.embedding_model_id = None
        self.embedding_size = None
        self.embedding_model = None  # HuggingFace model for embeddings

        self.client = Groq(api_key=api_key)

        self.enums = GroqEnums
        self.logger = logging.getLogger(__name__)
    
    def set_generation_model(self, model_id: str):
        self.generation_model_id = model_id
    
    def set_embedding_model(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size
        # Load HuggingFace model for embeddings
        try:
            self.embedding_model = SentenceTransformer(model_id)
            self.logger.info(f"Successfully loaded HuggingFace embedding model: {model_id}")
        except Exception as e:
            self.logger.error(f"Error loading HuggingFace embedding model: {e}")
            self.embedding_model = None
        
    def process_text(self, text: str):
        return text[:self.default_input_max_characters].strip()
        
    def generate_text(self, prompt: str, chat_history: list=[], max_output_tokens: int=None,
                             temperature: float=None):
        
        if not self.client:
            self.logger.error("Groq client is not initialized")
            return None

        if not self.generation_model_id:
            self.logger.error("Generation model is not initialized")
            return None

        max_output_tokens = max_output_tokens if max_output_tokens else self.default_output_max_characters
        temperature = temperature if temperature else self.default_temperature

        chat_history.append(
            self.construct_prompt(prompt=prompt, role=GroqEnums.USER.value)
        )

        response = self.client.chat.completions.create(
            model=self.generation_model_id,
            messages=chat_history,
            max_tokens=max_output_tokens,
            temperature=temperature
            )
        
        if not response or not response.choices or len(response.choices) == 0 or not response.choices[0].message:
            self.logger.error("Error while generating text")
            return None

        return response.choices[0].message.content


    def embed_text(self, text: str, document_type: str=None):
        """
        Embed text using HuggingFace sentence-transformers.
        Since Groq doesn't provide embedding API, we use HuggingFace models.
        """

        if not self.embedding_model:
            self.logger.error("Embedding model is not initialized. Call set_embedding_model first.")
            return None
        
        if not text or not text.strip():
            self.logger.error("Cannot embed empty text")
            return None
        
        try:
            
            # Generate embedding using HuggingFace model
            embedding = self.embedding_model.encode(text, convert_to_tensor=False)
            
            # Convert numpy array to list for consistency
            return embedding.tolist()
        except Exception as e:
            self.logger.error(f"Error while embedding text with HuggingFace: {e}")
            return None

    def construct_prompt(self, prompt: str, role: str):
        return {
            "role": role,
            "content": self.process_text(prompt)
        }
        