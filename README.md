# RAG Q&A System

A Retrieval-Augmented Generation (RAG) system for question answering using LangChain and OpenAI.

## Features

- 📄 **Document Processing**: Support for PDF, TXT, and other document formats
- 🔍 **Semantic Search**: Vector-based document retrieval using embeddings
- 🤖 **LLM Integration**: OpenAI GPT models for intelligent question answering
- 💾 **Vector Database**: ChromaDB for persistent vector storage
- 🎨 **Streamlit UI**: User-friendly web interface
- ⚡ **Fast Retrieval**: Efficient similarity search

## Installation

1. Clone this repository or navigate to the project directory

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
```

## Usage

### 1. Add Documents

Place your documents in the `documents/` folder. Supported formats:
- PDF files
- Text files
- Word documents (with additional dependencies)

### 2. Process Documents

```bash
python ingest.py
```

This will:
- Load documents from the `documents/` folder
- Split them into chunks
- Generate embeddings
- Store them in the vector database

### 3. Run the Q&A Interface

**Streamlit Web App:**
```bash
streamlit run app.py
```

**Command Line:**
```bash
python cli.py
```

## Project Structure

```
RAG/
├── app.py                 # Streamlit web interface
├── cli.py                 # Command-line interface
├── ingest.py             # Document processing and indexing
├── config.py             # Configuration management
├── src/
│   ├── document_loader.py    # Document loading utilities
│   ├── embeddings.py         # Embedding generation
│   ├── vector_store.py       # Vector database operations
│   └── qa_chain.py           # RAG chain implementation
├── documents/            # Place your documents here
├── chroma_db/           # Vector database storage (auto-generated)
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (create from .env.example)
└── README.md           # This file
```

## Configuration

Edit `.env` to customize:
- `OPENAI_API_KEY`: Your OpenAI API key
- `EMBEDDING_MODEL`: Embedding model (default: text-embedding-ada-002)
- `LLM_MODEL`: Language model (default: gpt-3.5-turbo)
- `CHUNK_SIZE`: Document chunk size (default: 1000)
- `CHUNK_OVERLAP`: Overlap between chunks (default: 200)

## How It Works

1. **Document Ingestion**: Documents are loaded and split into smaller chunks
2. **Embedding Generation**: Each chunk is converted to a vector embedding
3. **Vector Storage**: Embeddings are stored in ChromaDB for fast retrieval
4. **Question Processing**: User questions are embedded using the same model
5. **Retrieval**: Most relevant document chunks are retrieved via similarity search
6. **Answer Generation**: LLM generates answers based on retrieved context

## Examples

**Example Questions:**
- "What is the main topic of the documents?"
- "Summarize the key points about [topic]"
- "What are the recommendations for [specific area]?"

## Troubleshooting

- **API Key Error**: Ensure your OpenAI API key is correctly set in `.env`
- **No Documents**: Make sure documents are in the `documents/` folder
- **Import Errors**: Reinstall dependencies with `pip install -r requirements.txt`

## License

MIT License
