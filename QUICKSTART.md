# Quick Start Guide

This guide will help you get started with the RAG Q&A system in just a few minutes.

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- pip (Python package manager)

## Setup Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy the example environment file
cp .env.example .env
```

Then edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=sk-your-actual-key-here
```

### 3. Add Documents

Place your documents (PDF or TXT files) in the `documents/` folder. Sample documents are already included to get you started.

### 4. Process Documents

Run the ingestion script to process and index your documents:

```bash
python ingest.py
```

This will:
- Load all documents from the `documents/` folder
- Split them into chunks
- Generate embeddings
- Store them in ChromaDB

### 5. Start Asking Questions

**Option A: Web Interface (Recommended)**
```bash
streamlit run app.py
```

This will open a web browser with an interactive Q&A interface.

**Option B: Command Line**

Interactive mode:
```bash
python cli.py
```

Single question:
```bash
python cli.py "What is RAG?"
```

## Example Questions to Try

With the included sample documents, you can ask:

- "What is Retrieval-Augmented Generation?"
- "Explain the components of a RAG system"
- "What are the benefits of using RAG?"
- "What is machine learning?"
- "What are the types of machine learning?"
- "How does deep learning differ from traditional machine learning?"
- "What are the applications of AI in healthcare?"

## Troubleshooting

### API Key Error
Make sure your `.env` file has the correct OpenAI API key:
```
OPENAI_API_KEY=sk-...
```

### No Documents Found
Ensure documents are in the `documents/` folder before running `ingest.py`

### Import Errors
Reinstall dependencies:
```bash
pip install -r requirements.txt --upgrade
```

### ChromaDB Errors
Delete the `chroma_db/` folder and run `ingest.py` again

## Next Steps

- Add your own documents to the `documents/` folder
- Customize the configuration in `.env`
- Modify prompts in `src/qa_chain.py`
- Adjust chunk size and overlap for better results
- Experiment with different LLM models

## Project Structure

```
RAG/
├── app.py                    # Streamlit web interface
├── cli.py                    # Command-line interface
├── ingest.py                 # Document processing script
├── config.py                 # Configuration
├── src/
│   ├── document_loader.py    # Document loading
│   ├── embeddings.py         # Embedding generation
│   ├── vector_store.py       # Vector database
│   └── qa_chain.py           # Q&A chain
├── documents/                # Your documents
├── requirements.txt          # Dependencies
└── .env                      # Configuration (create this)
```

## Support

For issues or questions:
1. Check the main README.md
2. Review the configuration in `.env`
3. Ensure all dependencies are installed
4. Verify your OpenAI API key is valid

Happy querying! 🚀
