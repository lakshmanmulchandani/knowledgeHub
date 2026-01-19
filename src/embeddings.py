"""
Embedding generation using local SentenceTransformers
"""
from sentence_transformers import SentenceTransformer
from langchain_community.embeddings import HuggingFaceEmbeddings

class EmbeddingGenerator:
    """Generate embeddings for text using local SentenceTransformers"""
    def __init__(self, model: str = None):
        self.model = model or "all-MiniLM-L6-v2"
        self.embeddings = HuggingFaceEmbeddings(model_name=self.model)

    def get_embeddings(self):
        """Return the embeddings instance (for langchain)"""
        return self.embeddings

    def embed_query(self, text: str):
        """Embed a single query text"""
        return self.embeddings.embed_query(text)

    def embed_documents(self, texts: list):
        """Embed a list of documents"""
        return self.embeddings.embed_documents(texts)

if __name__ == "__main__":
    # Test embeddings
    gen = EmbeddingGenerator()
    test_text = "This is a test document for embedding generation"
    embedding = gen.embed_query(test_text)
    print(f"Embedding dimension: {len(embedding)}")
    print(f"First 5 values: {embedding[:5]}")
