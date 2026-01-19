"""
Test script to verify the RAG system setup
"""
import os
import sys


def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    
    packages = [
        'langchain',
        'langchain_community',
        'langchain_google_genai',
        'google_generativeai',
        'chromadb',
        'pypdf',
        'dotenv',
        'streamlit',
    ]
    
    failed = []
    for package in packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} - NOT FOUND")
            failed.append(package)
    
    if failed:
        print(f"\n❌ Missing packages: {', '.join(failed)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    print("✓ All packages installed\n")
    return True


def test_config():
    """Test configuration"""
    print("Testing configuration...")
    
    try:
        from config import Config
        
        # Check .env file
        if not os.path.exists('.env'):
            print("  ⚠ .env file not found")
            print("  Copy .env.example to .env and add your API key")
            return False
        
        print("  ✓ .env file exists")
        
        # Check API key
        if Config.LLM_PROVIDER == "gemini":
            if not Config.GOOGLE_API_KEY or Config.GOOGLE_API_KEY == "your_google_api_key_here":
                print("  ⚠ GOOGLE_API_KEY not set or placeholder")
                return False
            print("  ✓ GOOGLE_API_KEY configured")
        else:
            print("  ⚠ Unexpected LLM provider; expected 'gemini'")
            return False
        
        print(f"  ✓ Model: {Config.LLM_MODEL}")
        print(f"  ✓ Embeddings: {Config.EMBEDDING_MODEL}")
        
        print("✓ Configuration valid\n")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def test_documents():
    """Test documents folder"""
    print("Testing documents...")
    
    from config import Config
    
    if not os.path.exists(Config.DOCUMENTS_DIR):
        print(f"  ⚠ Documents folder not found: {Config.DOCUMENTS_DIR}")
        return False
    
    print(f"  ✓ Documents folder exists")
    
    # Count documents
    pdf_files = []
    txt_files = []
    
    for root, dirs, files in os.walk(Config.DOCUMENTS_DIR):
        for file in files:
            if file.endswith('.pdf'):
                pdf_files.append(file)
            elif file.endswith('.txt'):
                txt_files.append(file)
    
    print(f"  ✓ Found {len(pdf_files)} PDF files")
    print(f"  ✓ Found {len(txt_files)} TXT files")
    
    if len(pdf_files) + len(txt_files) == 0:
        print("  ⚠ No documents found. Add PDF or TXT files to process.")
    
    print()
    return True


def test_vector_store():
    """Test vector store"""
    print("Testing vector store...")
    
    from config import Config
    
    if not os.path.exists(Config.CHROMA_PERSIST_DIRECTORY):
        print(f"  ⚠ Vector store not created yet")
        print(f"  Run 'python ingest.py' to create it")
        return False
    
    print(f"  ✓ Vector store exists at {Config.CHROMA_PERSIST_DIRECTORY}")
    
    try:
        from src.vector_store import VectorStore
        vs = VectorStore()
        vs.load_existing()
        print("  ✓ Vector store loaded successfully")
        print("✓ Vector store ready\n")
        return True
    except Exception as e:
        print(f"  ✗ Error loading vector store: {e}")
        return False


def test_qa_system():
    """Test Q&A system"""
    print("Testing Q&A system...")
    
    try:
        from src.qa_chain import QAChain
        
        qa = QAChain()
        qa.create_qa_chain()
        print("  ✓ Q&A chain created")
        
        # Try a test query
        result = qa.ask("What is this about?", return_sources=False)
        print("  ✓ Test query successful")
        print(f"  Answer preview: {result['answer'][:100]}...")
        
        print("✓ Q&A system working\n")
        return True
        
    except Exception as e:
        print(f"  ✗ Error: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("RAG Q&A System - Test Suite")
    print("="*60 + "\n")
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Documents", test_documents),
        ("Vector Store", test_vector_store),
        ("Q&A System", test_qa_system),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ {name} test failed with error: {e}\n")
            results.append((name, False))
    
    # Summary
    print("="*60)
    print("Test Summary")
    print("="*60)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    
    print(f"\nPassed: {passed}/{total}")
    
    if passed == total:
        print("\n🎉 All tests passed! Your RAG system is ready to use.")
        print("\nNext steps:")
        print("  - Run 'streamlit run app.py' for web interface")
        print("  - Run 'python cli.py' for command-line interface")
    else:
        print("\n⚠ Some tests failed. Please fix the issues above.")
        
        if not results[0][1]:  # Imports failed
            print("\nRun: pip install -r requirements.txt")
        
        if not results[1][1]:  # Config failed
            print("\n1. Copy .env.example to .env")
            print("2. Add your OpenAI API key to .env")
        
        if not results[3][1]:  # Vector store not ready
            print("\nRun: python ingest.py")
    
    print()


if __name__ == "__main__":
    main()
