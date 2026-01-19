"""
Command-line interface for RAG Q&A System
"""
import sys
from src.qa_chain import QAChain
from config import Config


def main():
    """Main CLI function"""
    print("\n" + "="*60)
    print("RAG Q&A System - Command Line Interface")
    print("="*60)
    
    # Check configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
        print("\nPlease:")
        print("1. Copy .env.example to .env")
        print("2. Add your OPENAI_API_KEY to the .env file")
        return
    
    # Check if vector store exists
    import os
    if not os.path.exists(Config.CHROMA_PERSIST_DIRECTORY):
        print(f"\n❌ Vector store not found at {Config.CHROMA_PERSIST_DIRECTORY}")
        print("\nPlease run document ingestion first:")
        print("  python ingest.py")
        return
    
    # Initialize QA chain
    print("\nInitializing Q&A system...")
    try:
        qa = QAChain()
        qa.create_qa_chain()
        print("✓ System ready!\n")
    except Exception as e:
        print(f"\n❌ Error initializing system: {e}")
        return
    
    # Check if question provided as argument
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
        print(f"Question: {question}\n")
        
        try:
            result = qa.ask(question)
            print(f"Answer: {result['answer']}\n")
            
            if 'sources' in result and result['sources']:
                print(f"Sources ({len(result['sources'])} documents):")
                for i, source in enumerate(result['sources'], 1):
                    print(f"\n  [{i}] {source['metadata'].get('source', 'Unknown')}")
                    print(f"      {source['content'][:150]}...")
        except Exception as e:
            print(f"❌ Error: {e}")
    else:
        # Interactive mode
        qa.chat()


if __name__ == "__main__":
    main()
