# RAG Q&A System - Instructor's Walkthrough Guide

## Table of Contents

1. [Course Overview](#course-overview)
2. [Learning Objectives](#learning-objectives)
3. [Prerequisites & Setup](#prerequisites--setup)
4. [Architecture Deep Dive](#architecture-deep-dive)
5. [Step-by-Step Code Walkthrough](#step-by-step-code-walkthrough)
6. [Hands-On Exercises](#hands-on-exercises)
7. [Common Issues & Troubleshooting](#common-issues--troubleshooting)
8. [Extensions & Challenges](#extensions--challenges)
9. [Assessment Rubric](#assessment-rubric)

---

## Course Overview

### What Students Will Build

Students will create a **Retrieval-Augmented Generation (RAG) System** that combines traditional information retrieval with large language models (LLMs) to create an intelligent Q&A system. This is a real-world AI pattern used by ChatGPT plugins, enterprise search systems, and document analysis tools.

### Why This Project Matters

**Real-World Application**: RAG is the architecture behind:
- ChatGPT's knowledge cutoff workarounds
- Enterprise document Q&A systems
- Legal document analysis tools
- Medical research systems
- Technical documentation assistants

**Key Learning Value**:
- Understand embedding vectors and semantic search
- Learn to integrate LLMs into applications
- Practice working with vector databases
- Build end-to-end AI applications with multiple components
- Deploy user-facing interfaces with Streamlit

### Project Timeline

| Phase | Time | Activities |
|-------|------|-----------|
| **Orientation** | 1 hour | Intro to RAG, architecture overview, setup |
| **Core Implementation** | 2-3 hours | Walk through code components, explain each piece |
| **Hands-On Lab** | 2-3 hours | Students modify code, experiment with parameters |
| **Presentations** | 1 hour | Students demo their versions with custom documents |

---

## Learning Objectives

### By the End of This Course, Students Will:

**Conceptual Understanding**
- [ ] Explain what Retrieval-Augmented Generation is and why it's needed
- [ ] Describe the flow from document to answer (end-to-end pipeline)
- [ ] Compare RAG vs. fine-tuning vs. in-context learning
- [ ] Understand the role of embeddings in semantic search

**Technical Skills**
- [ ] Load and preprocess documents in Python
- [ ] Generate embeddings using Google Gemini API
- [ ] Store and retrieve vectors from ChromaDB
- [ ] Create LangChain chains for RAG workflows
- [ ] Build interfaces with Streamlit
- [ ] Work with LLM APIs (Google Gemini)

**Applied Experience**
- [ ] Set up a complete RAG system end-to-end
- [ ] Troubleshoot common setup issues
- [ ] Tune system parameters (chunk size, temperature, top-k)
- [ ] Evaluate answer quality
- [ ] Extend the system with new features

---

## Prerequisites & Setup

### Before Class

**Hardware Requirements:**
- 4GB RAM minimum (8GB recommended)
- 2GB free disk space
- Stable internet connection (for API calls)

**Student Knowledge:**
- Basic Python (functions, classes, imports)
- Understanding of command line/terminal
- Familiarity with pip and virtual environments
- Basic understanding of APIs and environment variables

### Installation Walkthrough (30 minutes)

#### Step 1: Verify Python Installation

```bash
python --version  # Should be 3.8+
pip --version
```

**Teaching Point**: Show students how to check versions. Discuss why Python version matters (API changes, feature availability).

#### Step 2: Clone/Navigate to Project

```bash
# If starting fresh, clone from GitHub
git clone <repository-url>
cd RAG

# Or navigate to existing folder
cd /path/to/RAG
```

**Teaching Point**: Explain the project structure. Have students identify each folder's purpose.

#### Step 3: Create Virtual Environment

```bash
# Create virtual environment
python -m venv .venv

# Activate it
# On Windows:
.venv\Scripts\activate
# On Mac/Linux:
source .venv/bin/activate
```

**Teaching Point**: Why virtual environments? Isolation, reproducibility, dependency management. Demo the terminal prompt change to show activation.

#### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**Key Dependencies Explained:**
| Package | Purpose | Why It Matters |
|---------|---------|---------------|
| `langchain` | Framework for LLM chains | Simplifies prompt engineering and chaining |
| `langchain-google-genai` | Google Gemini integration | Connects to our LLM provider |
| `chromadb` | Vector database | Stores and retrieves embeddings |
| `pypdf` | PDF processing | Extracts text from PDF documents |
| `streamlit` | Web UI framework | Creates interactive user interface quickly |

#### Step 5: Configure API Key

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your Google API key
GOOGLE_API_KEY=your-actual-key-here
```

**Obtaining API Key:**
1. Visit https://makersuite.google.com/app/apikey
2. Create new API key (free tier available)
3. Copy and paste into .env

**Teaching Point**: 
- Discuss API security best practices
- Never commit `.env` to version control
- Show .gitignore includes .env
- Demonstrate that Config.py reads from environment variables

#### Step 6: Verify Setup

```bash
python test_setup.py
```

This script validates:
- ✓ Python version
- ✓ All packages installed
- ✓ API key configured
- ✓ Directory structure correct

**Common Setup Issues:**

| Issue | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError: No module named 'langchain'` | Packages not installed | Run `pip install -r requirements.txt` |
| `GOOGLE_API_KEY not found` | .env file missing or empty | Create .env and add your key |
| `Permission denied` on .venv\Scripts\activate | PowerShell execution policy | Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| `SSL: CERTIFICATE_VERIFY_FAILED` | SSL certificate issue | The ingest.py handles this with certifi |

---

## Architecture Deep Dive

### The RAG Pipeline: High-Level View

```
INPUT: User Question
    ↓
EMBEDDING: Convert question to vector
    ↓
RETRIEVAL: Find similar documents from database
    ↓
CONTEXT: Extract top K relevant chunks
    ↓
PROMPT: Combine context + question
    ↓
LLM: Generate answer using context
    ↓
OUTPUT: User-friendly answer
```

### Component Interaction Diagram

```
┌─────────────────────────────────────────────────────┐
│           USER INTERFACE LAYER                       │
├─────────────────────────────────────────────────────┤
│   app.py (Streamlit)    │    cli.py (Command Line)  │
└────────────┬────────────────────────────┬───────────┘
             │                            │
             └──────────────┬─────────────┘
                            ↓
         ┌──────────────────────────────────┐
         │   QA CHAIN (qa_chain.py)         │
         │  - Prompt template               │
         │  - LLM orchestration             │
         │  - Answer generation             │
         └────────────┬─────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        ↓             ↓             ↓
   ┌────────┐  ┌──────────┐  ┌────────────┐
   │Retriever │  │ LLM      │  │Embeddings  │
   │(Vector  │  │(Google   │  │(Google     │
   │ Store)  │  │ Gemini)  │  │ Gemini)    │
   └────────┘  └──────────┘  └────────────┘
        ↓
   ┌─────────────────────────────┐
   │  ChromaDB (Vector Database) │
   │  - Stores embeddings        │
   │  - Persisted in chroma_db/  │
   └────────────┬────────────────┘
                ↓
         ┌─────────────────┐
         │  documents/     │
         │  Ingested via   │
         │  ingest.py      │
         └─────────────────┘
```

### Key Concepts Explained

#### 1. **Embeddings**

**What it is**: A vector representation (list of numbers) that captures semantic meaning.

```
"The cat sat on the mat"  → [0.234, -0.123, 0.567, ...]  (1536 dimensions for Gemini)
"A feline rested on rug"  → [0.231, -0.125, 0.569, ...]  (similar vector)
"Python is a language"    → [0.891, 0.234, -0.234, ...]  (different vector)
```

**Why it matters**: Similar meanings → similar embeddings → can find relevant documents

**In Code** (`src/embeddings.py`):
- Uses Google Gemini API to generate embeddings
- Same model used for documents and questions (consistency!)
- Embeddings are 1536-dimensional vectors

#### 2. **Vector Database (ChromaDB)**

**What it is**: A database optimized for storing and searching vectors

```
Collection: rag_collection
├─ Document 1: "RAG is..." → embedding_1
├─ Document 2: "Retrieval means..." → embedding_2
├─ Document 3: "Generation uses..." → embedding_3
└─ Document 4: "Vectors are..." → embedding_4

Query: "What is retrieval?" → embedding_q
Result: Documents 1, 2 (highest similarity)
```

**Advantages**:
- Fast similarity search (hashing & indexing)
- Persistent storage (survives restarts)
- Metadata support (source file, page number)

**In Code** (`src/vector_store.py`):
- Creates embeddings from documents
- Stores in persistent ChromaDB directory
- Provides retriever interface for LangChain

#### 3. **LangChain QA Chain**

**What it is**: A structured pipeline combining retrieval + LLM generation

```
Chain Flow:
question → retriever → context (top-4 documents)
question + context → prompt_template → formatted_prompt
formatted_prompt → LLM → answer
```

**In Code** (`src/qa_chain.py`):
- Defines prompt template with placeholders
- Chains retriever + LLM with LCEL (LangChain Expression Language)
- Handles formatting and parsing

#### 4. **Document Processing Pipeline**

```
Raw Documents (PDF, TXT)
    ↓ (load)
Loaded Text
    ↓ (split into chunks)
Chunks (1000 chars, 200 overlap)
    ↓ (embed)
Vectors (1536 dimensions each)
    ↓ (store)
ChromaDB Collection
```

**Teaching Point**: Why splitting? 
- LLMs have token limits (can't process entire documents)
- Chunk overlap helps maintain context at boundaries
- Smaller chunks = more relevant retrieval

---

## Step-by-Step Code Walkthrough

### Phase 1: Document Ingestion (ingest.py)

**Purpose**: Convert raw documents to searchable vectors

#### Code Flow:

```python
def main():
    # Step 1: Load documents
    loader = DocumentLoader()
    documents = loader.load_directory()  # Read all files
    
    # Step 2: Split into chunks
    chunks = loader.split_documents(
        documents,
        chunk_size=1000,      # 1000 characters per chunk
        chunk_overlap=200     # 200 char overlap
    )
    
    # Step 3: Create embeddings
    vector_store = VectorStore()
    vector_store.create_from_documents(chunks)
    
    # Step 4: Store in ChromaDB
    # (Persisted to ./chroma_db/ - survives restart)
```

**Teaching Points**:

**Q: Why chunk overlap?**
- A: Prevents concepts from being split across chunk boundaries
- Example: "The key insight is... RAG improves..." 
  - Without overlap: "key insight" might be missed
  - With overlap: preserved in both chunks

**Q: Why these specific chunk sizes?**
- A: Tuning based on:
  - Document complexity (longer for technical docs)
  - Retrieval quality (larger chunks = less precise)
  - API costs (fewer chunks = fewer embeddings = cheaper)

**Q: What if documents are 10MB?**
- A: The splitter handles it:
  1. Loads document completely
  2. Splits by paragraphs, sentences, then characters
  3. Creates manageable chunks

### Phase 2: Application Initialization (app.py - Streamlit)

**Purpose**: Create interactive web UI for Q&A

#### Key Functions:

```python
def initialize_session_state():
    """Initialize Streamlit session state (persists across interactions)"""
    if 'qa_chain' not in st.session_state:
        st.session_state.qa_chain = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
```

**Teaching Point**: Streamlit reruns the entire script on each interaction. Session state preserves variables between reruns (like instance variables in a class).

```python
def load_qa_system():
    """Load QA chain with spinner feedback"""
    if st.session_state.qa_chain is None:
        with st.spinner("Loading Q&A system..."):
            qa = QAChain()
            qa.create_qa_chain()
            st.session_state.qa_chain = qa
```

**Teaching Point**: Error handling is critical for production. The try-except shows best practices.

#### Streamlit Flow:

```
User opens app.py
    ↓ (Streamlit runs script)
Session state initialized
    ↓ (check if QA system loaded)
Load QA System (first run only)
    ↓
Display UI
    ↓
User asks question
    ↓ (Streamlit reruns script)
Process question → Generate answer
    ↓
Update chat history
    ↓
Display updated chat
```

### Phase 3: Question Answering (qa_chain.py)

**Purpose**: The core RAG logic

#### Code Breakdown:

```python
class QAChain:
    def __init__(self, ...):
        # Initialize LLM
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-pro",
            version = "v1",
            temperature=0.7  # Creativity level (0=factual, 1=creative)
        )
        
        # Initialize vector store
        self.vector_store = VectorStore()
        self.vector_store.load_existing()
```

**Teaching Point**: Temperature controls randomness:
- 0.0 = Always pick most likely token (deterministic, factual)
- 0.7 = Balanced (good for Q&A)
- 1.0 = Random sampling (creative, less coherent)

```python
def create_qa_chain(self):
    prompt_template = """Use the following context to answer the question.
    
Context: {context}
Question: {question}

Helpful Answer:"""
    
    # Chain components:
    self.retriever = self.vector_store.get_retriever()
    
    # LCEL (LangChain Expression Language):
    self.qa_chain = (
        {"context": retriever, "question": RunnablePassthrough()}
        | prompt
        | self.llm
        | output_parser
    )
```

**Teaching Point**: LCEL uses pipe operator (|) to compose operations:
- Left side: input processing
- Middle: templates and transformations
- Right side: LLM and parsing

```python
def answer_question(self, question: str, chat_history: str = ""):
    """Get answer with context"""
    result = self.qa_chain.invoke({
        "question": question,
        "chat_history": chat_history
    })
    return result
```

**What Happens**:
1. `question` → Embedded by Gemini
2. Embedding searched in ChromaDB → Top 4 matching chunks
3. Chunks + question → Formatted into prompt
4. Prompt → Sent to Gemini LLM
5. LLM → Generates answer
6. Parser → Cleans output
7. Return answer to user

### Phase 4: Vector Store Management (vector_store.py)

**Purpose**: Manage embedding storage and retrieval

```python
class VectorStore:
    def create_from_documents(self, documents):
        """Ingest documents into ChromaDB"""
        self.vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_function,
            persist_directory="./chroma_db"
        )
        # ChromaDB automatically persists to disk
```

**Teaching Point**: Persistence means:
- Data survives app restarts
- Multiple users can share same database
- No need to reingest documents each session

```python
def get_retriever(self, k: int = 4):
    """Return retriever for QA chain"""
    return self.vectorstore.as_retriever(search_kwargs={"k": k})
```

**Teaching Point**: k parameter = top-k results
- k=4: Gets 4 most similar chunks
- k=1: Very specific (might miss context)
- k=10: More context (more tokens, higher cost)
- Students can experiment with this parameter!

### Phase 5: Document Loading (src/document_loader.py)

**Purpose**: Extract text from various file formats

```python
def load_directory(self):
    """Load all documents from documents/ folder"""
    documents = []
    
    for file in os.listdir(self.documents_dir):
        if file.endswith('.pdf'):
            documents.extend(self._load_pdf(file))
        elif file.endswith('.txt'):
            documents.extend(self._load_text(file))
    
    return documents
```

**Teaching Point**: 
- Multiple file format support (extensible pattern)
- Easy to add new formats (docx, markdown, etc.)
- Each document has metadata (source filename)

---

## Hands-On Exercises

### Exercise 1: Hello RAG (20 minutes)

**Objective**: Students run the system and understand the flow

**Steps**:
1. Run `python ingest.py` to process sample documents
2. Run `streamlit run app.py`
3. Ask the sample questions provided
4. Observe: What answers are good? What's missing?

**Discussion**:
- Why did it answer some questions well?
- What information was missing?
- Where would it look for that info?

**Success Criteria**:
- ✓ System runs without errors
- ✓ Gets answers to basic questions
- ✓ Can see retrieved documents

---

### Exercise 2: Add Your Own Documents (30 minutes)

**Objective**: Students customize the knowledge base

**Steps**:
1. Create a text document about a topic they know
   - E.g., "notes from my class," "articles I saved," etc.
   
2. Save to `documents/` folder
   
3. Run `python ingest.py` again
   
4. Ask questions about their new document
   
5. Experiment:
   - What details does it remember?
   - How accurate is it?
   - Does it hallucinate?

**Discussion**:
- How would you fix inaccuracies?
- What would make it better?

**Variation**: 
- Have students add Wikipedia articles
- Add research papers (PDF)
- Add multiple documents and ask cross-domain questions

---

### Exercise 3: Parameter Tuning Lab (45 minutes)

**Objective**: Understand how parameters affect quality

**Setup**: Create `experiment.py`:

```python
from src.qa_chain import QAChain

# Test question
QUESTION = "What is Retrieval-Augmented Generation?"

# Experiment configurations
configs = [
    {"temperature": 0.2, "top_k": 2},
    {"temperature": 0.7, "top_k": 4},
    {"temperature": 1.0, "top_k": 8},
]

for config in configs:
    qa = QAChain(temperature=config["temperature"])
    qa.create_qa_chain(top_k=config["top_k"])
    answer = qa.answer_question(QUESTION)
    
    print(f"\nConfig: {config}")
    print(f"Answer: {answer}\n")
```

**Student Tasks**:
1. Run experiment with different parameters
2. Compare outputs - what changed?
3. Which combination seems best?
4. Why might those settings work?

**Parameters to Experiment With**:
- Temperature (0.1, 0.5, 0.9)
- Top-k results (1, 4, 8)
- Chunk size (500, 1000, 2000)
- Chunk overlap (0, 200, 500)

**Discussion Questions**:
- When would you use low temperature?
- When would you use high top-k?
- What's the trade-off between speed and quality?

---

### Exercise 4: Handle Edge Cases (45 minutes)

**Objective**: Build robust systems

**Scenarios**:

**4A: Question Outside Knowledge Base**
```python
qa = QAChain()
qa.create_qa_chain()

# Question not in documents
answer = qa.answer_question("What's the cure for cancer?")

# Expected: "I don't have information about..."
# Actual: System might hallucinate

# Task: How could you improve this?
# - Add confidence scores?
# - Check if any relevant documents were retrieved?
- Return source documents?
```

**4B: Ambiguous Questions**
```python
# Two possible interpretations
answer = qa.answer_question("What is it?")

# Task: How would you improve clarity?
# - Clarifying questions?
# - Context history?
# - Multi-turn conversation?
```

**4C: Document Quality**
```python
# Add a document with bad information
# "The Earth is flat. Gravity doesn't exist."

# Task: How does the system handle this?
# - It will confidently spread misinformation!
# - How might we verify answers?
# - What's the role of user verification?
```

**Student Tasks**:
1. Identify edge cases in your system
2. Write test cases
3. Implement improvements
4. Document trade-offs

---

### Exercise 5: Build a Custom Application (2-3 hours)

**Objective**: Create a domain-specific Q&A system

**Project Options**:

**Option A: Study Assistant**
- Ingest class notes
- Create flashcard generator
- Quiz mode with explanation

**Option B: Research Assistant**
- Load multiple research papers
- Find citations and connections
- Generate literature summary

**Option C: Documentation Assistant**
- Ingest project documentation
- Answer developer questions
- Link to source files

**Option D: Customer Support Bot**
- FAQ documents
- Product information
- Escalation logic

**Requirements**:
- [ ] Custom documents
- [ ] Modified prompt template (custom for domain)
- [ ] Feature beyond basic Q&A
- [ ] Error handling
- [ ] User-friendly interface
- [ ] Documentation

**Rubric**:
| Aspect | Points | Notes |
|--------|--------|-------|
| Functionality | 30 | Does it work? No crashes? |
| Customization | 20 | How specific to the domain? |
| UX | 20 | Is it user-friendly? |
| Documentation | 20 | Is it well-explained? |
| Bonus: Extra Feature | +10 | Creativity/usefulness |

---

## Common Issues & Troubleshooting

### Issue 1: API Key Errors

**Symptom**:
```
ValueError: GOOGLE_API_KEY not found
```

**Root Causes**:
- `.env` file doesn't exist
- `.env` exists but is empty
- `.env` has wrong variable name
- Key is invalid or revoked

**Solutions**:

```bash
# Check if .env exists
ls -la .env  # Mac/Linux
dir .env     # Windows

# Create if missing
cp .env.example .env

# Edit .env with your real key
# On Windows, use:
notepad .env

# Verify format (no spaces, no quotes)
GOOGLE_API_KEY=sk-your-actual-key-here
```

**Prevention**:
- Add print statement to config.py for debugging:
  ```python
  print(f"API Key present: {bool(Config.GOOGLE_API_KEY)}")
  print(f"API Key length: {len(Config.GOOGLE_API_KEY) if Config.GOOGLE_API_KEY else 0}")
  ```

---

### Issue 2: SSL Certificate Errors

**Symptom**:
```
ssl.SSLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed
```

**Root Cause**: SSL certificate chain validation failure when connecting to APIs

**Solution**: This is handled in `ingest.py`:
```python
import ssl
import certifi
os.environ['SSL_CERT_FILE'] = certifi.where()
```

**If still failing**:
```bash
# Reinstall certifi
pip install --upgrade certifi

# Or disable SSL verification (NOT recommended for production)
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
```

---

### Issue 3: Module Not Found

**Symptom**:
```
ModuleNotFoundError: No module named 'langchain'
```

**Root Causes**:
- Virtual environment not activated
- Dependencies not installed
- Wrong Python interpreter

**Solutions**:

```bash
# Activate virtual environment first!
.venv\Scripts\activate

# Verify virtual environment active
which python  # Should show path to .venv

# Install dependencies
pip install -r requirements.txt

# Verify installation
python -c "import langchain; print(langchain.__version__)"
```

---

### Issue 4: ChromaDB Connection Issues

**Symptom**:
```
Failed to connect to ChromaDB
Error loading vector store
```

**Root Causes**:
- Corrupted database
- Permission issues
- Disk full

**Solutions**:

```bash
# Option 1: Reset ChromaDB (lose all data!)
rm -rf chroma_db  # Mac/Linux
rmdir /s chroma_db  # Windows

# Reingest documents
python ingest.py

# Option 2: Check permissions
ls -la chroma_db/  # Should be readable/writable

# Option 3: Check disk space
df -h  # Mac/Linux
wmic logicaldisk get name,freespace  # Windows
```

---

### Issue 5: Out of Memory / Slow Ingest

**Symptom**:
```
MemoryError
Process hangs during ingest.py
```

**Root Causes**:
- Too many large documents
- Chunk size too large
- Embeddings generation is slow

**Solutions**:

```bash
# Option 1: Process fewer documents
# Delete some files from documents/

# Option 2: Reduce chunk size (in config.py)
CHUNK_SIZE = 500  # Instead of 1000

# Option 3: Increase chunk overlap carefully
CHUNK_OVERLAP = 100  # Balance vs memory

# Option 4: Process in batches
# Create separate folders and run ingest multiple times

# Monitor progress
# Add logging to ingest.py:
print(f"Processing document {i}/{total}: {filename}")
```

---

### Issue 6: Poor Answer Quality

**Symptom**:
```
Questions not answered well
System makes up information (hallucination)
Irrelevant context retrieved
```

**Diagnostics**:

```python
# Debug script - inspect retrieval
from src.qa_chain import QAChain

qa = QAChain()
qa.create_qa_chain()

question = "Your question here"

# Get retrieved documents
docs = qa.retriever.invoke(question)

print("Retrieved documents:")
for i, doc in enumerate(docs):
    print(f"\nDocument {i+1}:")
    print(f"Content: {doc.page_content[:200]}...")
    print(f"Similarity: [Need to calculate]")
```

**Solutions**:

| Problem | Solution | Why |
|---------|----------|-----|
| Wrong docs retrieved | Increase top_k to 8 | More chances to find relevant content |
| Too much context | Decrease top_k to 2 | Focused retrieval reduces noise |
| Hallucination | Lower temperature to 0.3 | More factual responses |
| Vague answers | Add clarifying prompt | "Be specific and cite sources" |
| Slow responses | Reduce top_k or chunk size | Faster API calls |

---

### Issue 7: "I don't know" vs. Hallucination

**Teaching Point**: Tension between helpfulness and honesty

**The Problem**:
```python
# Gemini might say:
"I don't have information about this in the provided documents."

# But students want:
"Based on my general knowledge, ..."

# This can lead to hallucinations
```

**Solution in Prompt**:

```python
prompt_template = """Use ONLY the following context to answer the question.
If the answer is not in the context, say "I don't have enough information."

DO NOT use general knowledge not in the provided context.

Context: {context}
Question: {question}

Answer (only using provided context):"""
```

**Discussion**: What's the right balance for different use cases?
- Q&A system: Precision > Recall (don't hallucinate)
- Creative system: Hallucination acceptable
- Medical system: Zero tolerance for hallucination

---

## Extensions & Challenges

### Extension 1: Multi-Turn Conversation

**Current**: Each question is independent

**Enhanced**: Chat history influences answers

**Implementation**:
```python
# Modify app.py
if user_input:
    # Convert chat history to string
    history_str = "\n".join([
        f"Q: {msg['question']}\nA: {msg['answer']}"
        for msg in st.session_state.chat_history
    ])
    
    answer = qa.answer_question(
        user_input,
        chat_history=history_str
    )
    
    st.session_state.chat_history.append({
        "question": user_input,
        "answer": answer
    })
```

**Why it matters**: Context from previous questions helps with follow-ups like "What about that?" or "Tell me more."

---

### Extension 2: Source Attribution

**Current**: Answer generated without source

**Enhanced**: Show which documents were used

**Implementation**:
```python
def answer_with_sources(self, question):
    # Retrieve documents
    docs = self.retriever.invoke(question)
    
    # Generate answer
    answer = self.qa_chain.invoke({"question": question})
    
    # Return with sources
    return {
        "answer": answer,
        "sources": [
            {
                "file": doc.metadata.get("source"),
                "excerpt": doc.page_content[:100]
            }
            for doc in docs
        ]
    }
```

**UI Improvement**:
```python
result = qa.answer_with_sources(question)
st.write(result["answer"])

with st.expander("📚 Sources"):
    for source in result["sources"]:
        st.write(f"**From**: {source['file']}")
        st.write(f"**Excerpt**: {source['excerpt']}...")
```

---

### Extension 3: Confidence Scoring

**Current**: All answers equal confidence

**Enhanced**: Show confidence levels

**Implementation**:
```python
def answer_with_confidence(self, question):
    docs = self.retriever.invoke(question)
    
    # Calculate similarity scores
    embeddings = self.vector_store.embedding_function
    question_embedding = embeddings.embed_query(question)
    
    # Get similarity for each doc
    similarities = [
        calculate_cosine_similarity(
            question_embedding,
            doc.metadata["embedding"]
        )
        for doc in docs
    ]
    
    confidence = sum(similarities) / len(similarities)
    
    answer = self.qa_chain.invoke({"question": question})
    
    return {
        "answer": answer,
        "confidence": confidence,  # 0 to 1
        "warning": confidence < 0.5
    }
```

**Usage**:
```python
result = qa.answer_with_confidence(question)
st.write(result["answer"])

if result["warning"]:
    st.warning(f"Low confidence (%.2f%%). Results may be inaccurate." % (result["confidence"]*100))
else:
    st.info(f"Confidence: {result['confidence']:.0%}")
```

---

### Extension 4: Document Summarization

**Current**: Raw chunks retrieved

**Enhanced**: Summarize for brevity

**Implementation**:
```python
def answer_with_summary(self, question):
    docs = self.retriever.invoke(question)
    
    # Summarize each document
    summaries = []
    for doc in docs:
        summary = self.llm.invoke(
            f"Summarize this in 1-2 sentences:\n{doc.page_content}"
        )
        summaries.append(summary)
    
    # Use summaries as context instead of full text
    context = "\n\n".join(summaries)
    answer = self.qa_chain.invoke({
        "question": question,
        "context": context
    })
    
    return answer
```

**Trade-off**: Shorter context but might lose detail

---

### Extension 5: Smart Document Upload

**Current**: Manual file placement

**Enhanced**: Upload via web UI

**Implementation**:
```python
import os
import shutil

st.sidebar.title("📄 Document Management")

uploaded_file = st.sidebar.file_uploader(
    "Upload a document",
    type=["txt", "pdf"]
)

if uploaded_file:
    # Save uploaded file
    file_path = os.path.join("documents", uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    st.sidebar.success(f"Saved {uploaded_file.name}")
    
    # Offer to reingest
    if st.sidebar.button("🔄 Reingest Documents"):
        os.system("python ingest.py")
        st.success("Documents processed!")
        st.rerun()
```

---

### Challenge 1: Compare Different LLMs

**Objective**: Understand trade-offs between models

**Task**: Create version that compares:
- Google Gemini (current)
- OpenAI GPT-3.5
- Open-source model (Llama via Ollama)

**Implementation**:
```python
from langchain_openai import ChatOpenAI
from langchain_community.llms import Ollama

# Test same question with different LLMs
question = "What is machine learning?"

llms = {
    "Gemini": ChatGoogleGenerativeAI(model="gemini-pro"),
    "GPT-3.5": ChatOpenAI(model="gpt-3.5-turbo"),
    "Llama": Ollama(model="llama2")
}

for name, llm in llms.items():
    answer = llm.invoke(question)
    print(f"\n{name}:\n{answer}")
```

**Comparison Metrics**:
- Speed
- Accuracy
- Creativity
- Cost
- Local vs. API

---

### Challenge 2: Evaluate Answer Quality

**Objective**: Systematically measure performance

**Metrics to Track**:

```python
# 1. Relevance: Does it answer the question?
# 2. Accuracy: Is it factually correct?
# 3. Completeness: Does it cover key points?
# 4. Clarity: Is it easy to understand?
# 5. Conciseness: Is it concise without cutting important info?

# Sample rubric
test_cases = [
    {
        "question": "What is RAG?",
        "expected": "Should explain retrieval and generation",
        "metrics": ["relevance", "completeness"]
    },
    {
        "question": "How does embedding work?",
        "expected": "Should mention vectors, semantic similarity",
        "metrics": ["accuracy", "clarity"]
    }
]

# Manual evaluation script
for test in test_cases:
    answer = qa.answer_question(test["question"])
    print(f"\nQ: {test['question']}")
    print(f"A: {answer}")
    print(f"Expected: {test['expected']}")
    print("Rate 1-5 for each metric:")
```

---

### Challenge 3: Reduce Hallucination

**Objective**: Build more truthful system

**Approaches**:

**Approach A: Prompt Engineering**
```python
# Add guardrails to prompt
prompt = """Answer based ONLY on the provided context.
If information is not in the context, respond with:
"This information is not available in my knowledge base."

Never make up facts or use general knowledge."""
```

**Approach B: Semantic Verification**
```python
def answer_with_verification(question):
    # Get answer
    answer = qa.answer_question(question)
    
    # Retrieve claims from answer
    claims = extract_claims(answer)  # Implement claim extraction
    
    # Verify each claim against documents
    verified = []
    for claim in claims:
        is_supported = check_in_documents(claim)
        verified.append({
            "claim": claim,
            "supported": is_supported
        })
    
    return {
        "answer": answer,
        "verified_claims": verified,
        "hallucination_risk": sum(not v["supported"] for v in verified) / len(verified)
    }
```

**Approach C: Human Review Loop**
```python
st.write(answer)

st.subheader("Was this answer accurate?")
col1, col2, col3 = st.columns(3)
with col1:
    if st.button("✓ Accurate"):
        save_feedback("accurate", question, answer)
with col2:
    if st.button("⚠️ Partially accurate"):
        save_feedback("partial", question, answer)
with col3:
    if st.button("✗ Inaccurate"):
        save_feedback("inaccurate", question, answer)
```

---

## Assessment Rubric

### Assessment 1: Conceptual Understanding (20 points)

| Aspect | Excellent | Good | Fair | Poor |
|--------|-----------|------|------|------|
| **RAG Concept** | Clearly explains retrieval + generation with examples | Understands basic RAG flow | Vague understanding | Cannot explain |
| **Pipeline Knowledge** | Can trace data from document to answer | Understands most components | Knows 2-3 components | Unclear |
| **Embedding Understanding** | Explains semantic meaning of vectors | Knows embeddings are vectors | Heard of embeddings | No understanding |
| **Architecture Choices** | Justifies why ChromaDB, why Gemini, etc. | Understands trade-offs | Follows tutorial | No reasoning |

**Total**: 20 points

---

### Assessment 2: Technical Implementation (30 points)

| Aspect | Excellent | Good | Fair | Poor |
|--------|-----------|------|------|------|
| **Setup Completion** | Environment fully configured, all tests pass | Minor configuration issues | Some issues but functional | Major setup failures |
| **Code Understanding** | Can modify and debug code confidently | Understands most code | Follows tutorials | Cannot read code |
| **Problem Solving** | Debugs issues independently | Debugs with hints | Needs step-by-step help | Cannot solve problems |
| **Code Quality** | Clean, documented, follows best practices | Generally well-written | Works but messy | Barely functional |

**Total**: 30 points

---

### Assessment 3: Hands-On Exercises (25 points)

| Exercise | Points | Criteria |
|----------|--------|----------|
| **Exercise 1: Hello RAG** | 5 | System runs, answers basic questions |
| **Exercise 2: Custom Documents** | 5 | Successfully added documents, system works |
| **Exercise 3: Parameter Tuning** | 5 | Tried different configs, noted differences |
| **Exercise 4: Edge Cases** | 5 | Identified issues, attempted solutions |
| **Exercise 5: Custom App** | 5 | Working feature beyond basic Q&A |

**Total**: 25 points

---

### Assessment 4: Final Project (25 points)

**Options**:
1. Domain-specific Q&A system
2. Enhanced application with custom feature
3. Research/analysis of RAG improvements

| Criteria | Points |
|----------|--------|
| **Functionality** | 8 |
| **Customization/Creativity** | 6 |
| **Documentation** | 5 |
| **Code Quality** | 4 |
| **Presentation** | 2 |

**Total**: 25 points

---

### Grading Scale

```
90-100: A - Excellent understanding and execution
80-89:  B - Good understanding, minor gaps
70-79:  C - Adequate understanding, some issues
60-69:  D - Basic understanding, significant gaps
<60:    F - Insufficient understanding
```

---

## Teaching Tips & Best Practices

### 1. Live Coding Sessions

**Best Practice**: Code along with students
- **Why**: Shows thought process, debugging, realistic workflow
- **How**: 
  - Demonstrate on projector
  - Make intentional mistakes → fix them
  - Explain reasoning aloud
  - Pause frequently for questions

### 2. Guided Discovery Questions

Instead of: "This is how embeddings work"
Ask: "If we want similar meanings to have similar vectors, what property should they share?"

**Benefits**:
- Deeper understanding
- Students feel ownership
- Reveals misconceptions early

### 3. Real-Time Experimentation

During lecture:
```bash
# Show what happens with different top_k values
python cli.py "Your question" --top_k=1
python cli.py "Your question" --top_k=4
python cli.py "Your question" --top_k=8
```

**Why**: Concrete, immediate feedback

### 4. Failure as Teaching Tool

When something breaks:
- **Don't hide it**: "Oh interesting, we got an error!"
- **Investigate together**: "What might cause this?"
- **Learn the fix**: "Here's how we solve this..."

**Students learn**:
- Debugging process
- Errors are normal
- Problem-solving skills

### 5. Industry Context

Connect to real applications:
- "ChatGPT uses this for knowledge cutoff"
- "Enterprises use this for internal documents"
- "This is how legal firms search case law"

### 6. Peer Teaching

Have students explain to peers:
- "Turn to your neighbor, explain embeddings in 30 seconds"
- Reveals understanding gaps
- Deepens learning

### 7. Progressive Difficulty

Structure exercises by difficulty:
```
Easy: Run existing system
Medium: Add documents, tune parameters
Hard: Modify code, build features
Expert: Research and innovation
```

Each student progresses at their own pace.

---

## Conclusion

This project teaches fundamental concepts in modern AI:
- How language models work
- Vector representations
- Information retrieval
- Full-stack application development

Students will understand not just **how** to build RAG systems, but **why** they work, and be prepared to apply these concepts to their own projects and careers.

### Key Takeaways for Students:

1. **Chunking**: Splitting documents into pieces
2. **Embeddings**: Converting text to vectors
3. **Retrieval**: Finding similar documents quickly
4. **Generation**: Using LLM to answer questions
5. **Prompt Engineering**: Shaping LLM behavior with prompts
6. **Evaluation**: Measuring quality and identifying issues

### Next Steps After This Course:

- **Advanced RAG**: Multi-hop retrieval, re-ranking, filtering
- **Scale Up**: Production deployment, optimization
- **Other Models**: Fine-tuning, custom embeddings
- **Real Applications**: Build RAG for your domain

---

## Appendix: Quick Reference

### File Locations & Purposes

```
Project Root/
├── app.py                      # Streamlit web interface
├── cli.py                      # Command-line interface
├── ingest.py                   # Document processing pipeline
├── config.py                   # Configuration management
├── test_setup.py               # Verification script
├── requirements.txt            # Python dependencies
├── .env                        # API keys (create this)
│
├── documents/                  # Your documents go here
│   ├── goku_chichi_story.txt
│   ├── sample_rag_guide.txt
│   └── ...
│
├── chroma_db/                  # Vector database (auto-created)
│   └── chroma.sqlite3
│
└── src/                        # Core modules
    ├── __init__.py
    ├── document_loader.py      # Load & split documents
    ├── embeddings.py           # Generate embeddings
    ├── vector_store.py         # ChromaDB management
    └── qa_chain.py             # RAG chain logic
```

### Command Reference

```bash
# Setup
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your API key

# Process documents
python ingest.py

# Run interfaces
streamlit run app.py              # Web UI
python cli.py                     # Interactive CLI
python cli.py "Your question"     # Single question

# Debugging
python test_setup.py              # Check configuration
```

### Key Classes & Methods

```python
# Document Loading
DocumentLoader().load_directory()
DocumentLoader().split_documents(docs, chunk_size, chunk_overlap)

# Embeddings
EmbeddingGenerator().get_embeddings()

# Vector Store
VectorStore().create_from_documents(documents)
VectorStore().load_existing()
VectorStore().get_retriever(k=4)

# Q&A Chain
QAChain().create_qa_chain()
QAChain().answer_question(question, chat_history)
```

---

**Last Updated**: January 5, 2026
**Version**: 1.0
**Instructor**: [Your Name]

