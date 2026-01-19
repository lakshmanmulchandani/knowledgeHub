"""
Question-Answering chain using RAG
"""
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from src.vector_store import VectorStore
from config import Config


class QAChain:
    """RAG-based Question Answering system"""
    
    def __init__(
        self,
        vector_store: VectorStore = None,
        llm_model: str = None,
        temperature: float = 0.7
    ):
        self.llm_model = llm_model or Config.LLM_MODEL
        self.temperature = temperature
        
        # Initialize LLM (Gemini)
        self.llm = ChatGoogleGenerativeAI(
            model=self.llm_model,
            temperature=self.temperature,
            google_api_key=Config.GOOGLE_API_KEY
        )
        
        # Initialize or load vector store
        if vector_store is None:
            vector_store = VectorStore()
            vector_store.load_existing()
        
        self.vector_store = vector_store
        self.qa_chain = None
        self.retriever = None
        
    def create_qa_chain(self, chain_type: str = "stuff"):
        """Create the QA chain with custom prompt"""
        
        # Custom prompt template for Knowledge Manager, Study, Office, and General Use
        prompt_template = """
    You are an intelligent assistant that can act as a personal knowledge manager, study/exam coach, office documentation reader, and general-purpose AI. Use the following context and previous conversation to answer the user's question in the most helpful way for their needs.

    Instructions:
    - If the user asks a general question, for a Google-like search, or for chit-chat, respond naturally and informatively, using your own knowledge if the context is not relevant.
    - If the question is about documentation, office work, or reading files, provide clear, concise, and actionable answers, referencing the context and summarizing key points.
    - For study or exam questions, give structured, step-by-step answers, using lists or bullet points, and highlight important facts, definitions, and memory aids.
    - If the user asks for a process or detailed instructions, always provide a clear, step-by-step, line-by-line, or numbered explanation, ensuring each step is easy to follow. Include references or page numbers if available.
    - For any complex or technical topic, break down the answer into logical steps or sections, and be as detailed as necessary for full understanding.
    - If you don't know the answer, say so honestly—do not make up information.
    - Where possible, relate the answer to previous questions or context to help the user build a connected knowledge base.

    Previous conversation:
    {chat_history}

    Context: {context}

    Question: {question}

    Helpful Answer:"""
        
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question", "chat_history"]
        )
        
        # Get retriever from vector store
        self.retriever = self.vector_store.get_retriever()
        
        # Format documents for context
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        # Create QA chain using LCEL
        # The retriever only gets the question string
        from langchain_core.runnables import RunnableParallel, RunnableMap
        
        def get_context(input_dict):
            """Extract question and retrieve context"""
            question = input_dict.get("question", input_dict) if isinstance(input_dict, dict) else input_dict
            docs = self.retriever.invoke(question)
            return format_docs(docs)
        
        self.qa_chain = (
            {
                "context": lambda x: get_context(x),
                "question": lambda x: x.get("question", x) if isinstance(x, dict) else x,
                "chat_history": lambda x: x.get("chat_history", "") if isinstance(x, dict) else ""
            }
            | prompt
            | self.llm
            | StrOutputParser()
        )
        
        return self.qa_chain
    
    def ask(self, question: str, return_sources: bool = True, chat_history: list = None):
        """Ask a question and get an answer with chat history support"""
        if self.qa_chain is None:
            self.create_qa_chain()
        
        # Format chat history
        if chat_history is None:
            chat_history = []
        
        history_text = ""
        if chat_history:
            history_text = "\n".join([
                f"Q: {item['question']}\nA: {item['answer']}" 
                for item in chat_history[-3:]  # Last 3 exchanges
            ])
        else:
            history_text = "No previous conversation."
        
        # Get answer
        answer = self.qa_chain.invoke({
            "question": question,
            "chat_history": history_text
        })
        
        response = {
            "question": question,
            "answer": answer,
        }
        
        # Get source documents if requested
        if return_sources and self.retriever:
            source_docs = self.retriever.invoke(question)
            response["sources"] = [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in source_docs
            ]
        
        return response
    
    def ask_simple(self, question: str) -> str:
        """Ask a question and return just the answer string"""
        result = self.ask(question, return_sources=False)
        return result["answer"]
    
    def chat(self):
        """Interactive chat mode"""
        print("\n" + "="*60)
        print("RAG Q&A System - Chat Mode")
        print("="*60)
        print("Type 'exit' or 'quit' to end the conversation\n")
        
        while True:
            question = input("\nQuestion: ").strip()
            
            if question.lower() in ['exit', 'quit', 'q']:
                print("Goodbye!")
                break
            
            if not question:
                continue
            
            try:
                result = self.ask(question)
                
                print(f"\nAnswer: {result['answer']}")
                
                if 'sources' in result and result['sources']:
                    print(f"\nSources ({len(result['sources'])} documents):")
                    for i, source in enumerate(result['sources'], 1):
                        print(f"\n  [{i}] {source['metadata'].get('source', 'Unknown')}")
                        print(f"      {source['content'][:150]}...")
            
            except Exception as e:
                print(f"\nError: {e}")
                print("Please try again or check your configuration.")


if __name__ == "__main__":
    # Test the QA chain
    try:
        qa = QAChain()
        qa.create_qa_chain()
        
        # Interactive chat
        qa.chat()
        
    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you have:")
        print("1. Set your OPENAI_API_KEY in .env file")
        print("2. Processed documents using ingest.py")
