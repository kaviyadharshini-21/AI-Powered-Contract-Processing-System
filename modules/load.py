import re
import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

def clean_text(text):
    """Clean text by removing excessive whitespace and line breaks."""
    # Remove excessive whitespace and line breaks
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text

def load_and_process_pdf(file_path):
    """Load PDF document and process it into chunks."""
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        # Load PDF pages lazily
        loader = PyPDFLoader(file_path)
        docs_lazy = loader.lazy_load()
        
        # Collect documents (pages) into a list
        docs = []
        for doc in docs_lazy:
            docs.append(doc)
        
        # Clean the page content in docs
        for page in docs:
            page.page_content = clean_text(page.page_content)
        
        # Define separators for logical splitting by clauses/sections
        separators = ["Section ", "Clause ", "\n\n", "\n", ". "]
        
        # Initialize RecursiveCharacterTextSplitter with custom separators
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=6000,
            chunk_overlap=100,
            separators=separators
        )
        
        # Split all pages into chunks
        all_chunks = []
        for page in docs:
            chunks = text_splitter.split_text(page.page_content)
            all_chunks.extend(chunks)
        
        print(f"Successfully loaded PDF: {file_path}")
        print(f"Total pages: {len(docs)}")
        print(f"Total chunks: {len(all_chunks)}")
        print(f"Sample chunks: {all_chunks[:2]}")
        
        return all_chunks
        
    except Exception as e:
        print(f"Error loading PDF: {e}")
        return None

def main():
    """Main function to demonstrate PDF loading."""
    # Hardcoded file path
    file_path = "D:\\myself\\optisol\\data\\SampleContract.pdf"
    
    # Load and process the PDF
    chunks = load_and_process_pdf(file_path)
    
    if chunks:
        print(f"\nSuccessfully processed {len(chunks)} chunks from the PDF.")
        return chunks
    else:
        print("Failed to load PDF.")
        return None

if __name__ == "__main__":
    main()

