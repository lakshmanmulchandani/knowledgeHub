"""
Vector store management using ChromaDB
"""
from typing import List, Optional
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from src.embeddings import EmbeddingGenerator
from config import Config


class VectorStore:
    """Manages vector storage and retrieval using ChromaDB"""
    
    def __init__(
        self,
        persist_directory: str = None,
        embedding_function = None
    ):
        self.persist_directory = persist_directory or Config.CHROMA_PERSIST_DIRECTORY
        
        if embedding_function is None:
            embedding_gen = EmbeddingGenerator()
            embedding_function = embedding_gen.get_embeddings()
        
        self.embedding_function = embedding_function
        self.vectorstore = None
    
    def create_from_documents(
        self,
        documents: List[Document],
        collection_name: str = "rag_collection"
    ) -> Chroma:
        """Create a new vector store from documents"""
        print(f"Creating vector store with {len(documents)} documents...")
        
        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_function,
            persist_directory=self.persist_directory,
            collection_name=collection_name
        )
        
        print(f"Vector store created and persisted to {self.persist_directory}")
        return self.vectorstore
    
    def load_existing(
        self,
        collection_name: str = "rag_collection"
    ) -> Optional[Chroma]:
        """Load an existing vector store"""
        try:
            self.vectorstore = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embedding_function,
                collection_name=collection_name
            )
            print(f"Loaded existing vector store from {self.persist_directory}")
            return self.vectorstore
        except Exception as e:
            print(f"Error loading vector store: {e}")
            return None
    
    def add_documents(self, documents: List[Document]):
        """Add documents to existing vector store"""
        if self.vectorstore is None:
            raise ValueError("Vector store not initialized. Load or create first.")
        
        self.vectorstore.add_documents(documents)
        print(f"Added {len(documents)} documents to vector store")
    
    def similarity_search(
        self,
        query: str,
        k: int = None
    ) -> List[Document]:
        """Search for similar documents"""
        if self.vectorstore is None:
            raise ValueError("Vector store not initialized. Load or create first.")
        
        k = k or Config.TOP_K_RESULTS
        results = self.vectorstore.similarity_search(query, k=k)
        return results
    
    def similarity_search_with_score(
        self,
        query: str,
        k: int = None
    ) -> List[tuple]:
        """Search for similar documents with relevance scores"""
        if self.vectorstore is None:
            raise ValueError("Vector store not initialized. Load or create first.")
        
        k = k or Config.TOP_K_RESULTS
        results = self.vectorstore.similarity_search_with_score(query, k=k)
        return results
    
    def get_retriever(self, search_kwargs: dict = None):
        """Get a retriever instance for the vector store"""
        if self.vectorstore is None:
            raise ValueError("Vector store not initialized. Load or create first.")
        
        if search_kwargs is None:
            search_kwargs = {"k": Config.TOP_K_RESULTS}
        
        return self.vectorstore.as_retriever(search_kwargs=search_kwargs)
    
    def delete_collection(self):
        """Delete the vector store collection"""
        if self.vectorstore is not None:
            self.vectorstore.delete_collection()
            print("Vector store collection deleted")


if __name__ == "__main__":
    # Test vector store
    from src.document_loader import DocumentLoader
    
    loader = DocumentLoader()
    docs = loader.load_directory()
    
    if docs:
        chunks = loader.split_documents(docs)
        
        vs = VectorStore()
        vs.create_from_documents(chunks)
        
        # Test search
        results = vs.similarity_search("test query", k=2)
        print(f"\nFound {len(results)} results")
        for i, doc in enumerate(results):
            print(f"\nResult {i+1}:")
            print(doc.page_content[:200])
    else:
        print("No documents found for testing.")
