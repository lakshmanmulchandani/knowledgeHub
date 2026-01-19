"""
Configuration management for the RAG Q&A system
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Application configuration"""
    
    # LLM Provider
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini")
    
    # Google Gemini Configuration
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    
    # Model Configuration
    EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "models/embedding-001")
    LLM_MODEL = os.getenv("LLM_MODEL", "gemini-pro")
    
    # Document Processing
    CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))
    CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))
    
    # Vector Database
    CHROMA_PERSIST_DIRECTORY = os.getenv("CHROMA_PERSIST_DIRECTORY", "./chroma_db")

    # Documents Directory
    DOCUMENTS_DIR = "./documents"

    # Retrieval Configuration
    TOP_K_RESULTS = int(os.getenv("TOP_K_RESULTS", "4"))

    # LLM Temperature
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

    # API Version
    API_VERSION = os.getenv("version", "v1")
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if cls.LLM_PROVIDER == "gemini":
            if not cls.GOOGLE_API_KEY or cls.GOOGLE_API_KEY == "your_google_api_key_here":
                raise ValueError(
                    "GOOGLE_API_KEY not found. Please set it in your .env file.\n"
                    "Get a free key at: https://makersuite.google.com/app/apikey"
                )
        return True


# Validate configuration on import (but allow app to start without it)
if __name__ != "__main__":
    try:
        Config.validate()
    except ValueError as e:
        import sys
        print(f"⚠️ Configuration warning: {e}", file=sys.stderr)
