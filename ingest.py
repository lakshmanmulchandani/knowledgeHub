"""
Document ingestion script - Process and index documents
"""
import os
import ssl
import certifi

# Set proper SSL certificate
os.environ['SSL_CERT_FILE'] = certifi.where()

from src.document_loader import DocumentLoader
from src.vector_store import VectorStore
from config import Config


def main():
    """Main ingestion function"""
    print("\n" + "="*60)
    print("Document Ingestion - RAG Q&A System")
    print("="*60 + "\n")
    
    # Check if documents directory exists
    if not os.path.exists(Config.DOCUMENTS_DIR):
        os.makedirs(Config.DOCUMENTS_DIR)
        print(f"Created documents directory: {Config.DOCUMENTS_DIR}")
        print(f"\nPlease add your documents to '{Config.DOCUMENTS_DIR}' and run again.")
        return
    
    # Load documents
    print("Step 1: Loading documents...")
    loader = DocumentLoader()
    documents = loader.load_directory()
    
    if not documents:
        print(f"\nNo documents found in '{Config.DOCUMENTS_DIR}'")
        print("Please add PDF or TXT files and run again.")
        return
    
    print(f"✓ Loaded {len(documents)} documents")
    
    # Split documents
    print("\nStep 2: Splitting documents into chunks...")
    chunks = loader.split_documents(
        documents,
        chunk_size=Config.CHUNK_SIZE,
        chunk_overlap=Config.CHUNK_OVERLAP
    )
    print(f"✓ Created {len(chunks)} chunks")
    
    # Create vector store
    print("\nStep 3: Creating embeddings and vector store...")
    print("(This may take a few minutes depending on document size)")
    
    vector_store = VectorStore()
    vector_store.create_from_documents(chunks)
    
    print(f"\n✓ Vector store created successfully!")
    print(f"✓ Persisted to: {Config.CHROMA_PERSIST_DIRECTORY}")
    
    # Test the vector store
    print("\n" + "="*60)
    print("Testing vector store with a sample query...")
    print("="*60)
    
    test_query = "What is this document about?"
    results = vector_store.similarity_search(test_query, k=2)
    
    print(f"\nQuery: {test_query}")
    print(f"Found {len(results)} relevant chunks:\n")
    
    for i, doc in enumerate(results, 1):
        print(f"[{i}] {doc.metadata.get('source', 'Unknown source')}")
        print(f"    {doc.page_content[:200]}...\n")
    
    print("="*60)
    print("Ingestion completed successfully!")
    print("="*60)
    print("\nNext steps:")
    print("1. Run 'streamlit run app.py' for web interface")
    print("2. Run 'python cli.py' for command-line interface")
    print()


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Error during ingestion: {e}")
        print("\nPlease check:")
        print("1. Your OPENAI_API_KEY is set in .env file")
        print("2. You have installed all requirements: pip install -r requirements.txt")
        print("3. Your documents are in the correct format (PDF, TXT)")
