"""
Document loading utilities for various file formats
"""
import os
from typing import List
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    DirectoryLoader,
)
from langchain_core.documents import Document
from config import Config


class DocumentLoader:
    """Handles loading documents from various sources"""
    
    def __init__(self, documents_dir: str = None):
        self.documents_dir = documents_dir or Config.DOCUMENTS_DIR
        
    def load_pdf(self, file_path: str) -> List[Document]:
        """Load a PDF file"""
        loader = PyPDFLoader(file_path)
        docs = loader.load()
        print(f"  → PDF: {file_path} - {len(docs)} pages loaded")
        return docs
    
    def load_text(self, file_path: str) -> List[Document]:
        """Load a text file"""
        loader = TextLoader(file_path, encoding='utf-8')
        return loader.load()
    
    def load_directory(self, file_pattern: str = "**/*.pdf") -> List[Document]:
        """Load all documents from a directory"""
        if not os.path.exists(self.documents_dir):
            os.makedirs(self.documents_dir)
            print(f"Created documents directory: {self.documents_dir}")
            return []
        
        documents = []
        
        # Load PDFs
        try:
            pdf_loader = DirectoryLoader(
                self.documents_dir,
                glob="**/*.pdf",
                loader_cls=PyPDFLoader
            )
            pdf_docs = pdf_loader.load()
            documents.extend(pdf_docs)
            print(f"Loaded {len(pdf_docs)} PDF documents")
            if pdf_docs:
                # Show detailed info about each PDF
                for doc in pdf_docs[:3]:  # Show first 3 pages
                    source = doc.metadata.get('source', 'Unknown')
                    page = doc.metadata.get('page', '?')
                    content_len = len(doc.page_content)
                    print(f"  → {source} (page {page}): {content_len} chars")
        except Exception as e:
            print(f"Error loading PDFs: {e}")
        
        # Load text files
        try:
            txt_loader = DirectoryLoader(
                self.documents_dir,
                glob="**/*.txt",
                loader_cls=TextLoader,
                loader_kwargs={'encoding': 'utf-8'}
            )
            txt_docs = txt_loader.load()
            documents.extend(txt_docs)
            print(f"Loaded {len(txt_docs)} text documents")
        except Exception as e:
            print(f"Error loading text files: {e}")
        
        return documents
    
    def split_documents(
        self, 
        documents: List[Document],
        chunk_size: int = None,
        chunk_overlap: int = None
    ) -> List[Document]:
        """Split documents into smaller chunks"""
        from langchain_text_splitters import RecursiveCharacterTextSplitter
        
        chunk_size = chunk_size or Config.CHUNK_SIZE
        chunk_overlap = chunk_overlap or Config.CHUNK_OVERLAP
        
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )
        
        splits = text_splitter.split_documents(documents)
        print(f"Split {len(documents)} documents into {len(splits)} chunks")
        return splits


if __name__ == "__main__":
    # Test the document loader
    loader = DocumentLoader()
    docs = loader.load_directory()
    if docs:
        chunks = loader.split_documents(docs)
        print(f"Total chunks: {len(chunks)}")
        print(f"Sample chunk: {chunks[0].page_content[:200]}...")
    else:
        print("No documents found. Add documents to the 'documents/' folder.")
