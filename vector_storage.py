from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from chunking_engine import get_structured_chunks
import os

# 1. Global Initialization (Do this once to save RAM and Time)
MODEL_NAME = "all-MiniLM-L6-v2"
INDEX_PATH = "faiss_rbi_index"

# Load embeddings once globally
embeddings = HuggingFaceEmbeddings(model_name=MODEL_NAME)

def build_vector_db():
    """Fetches chunks, creates embeddings, and saves the index."""
    print("🚀 Fetching structured chunks from PDF...")
    chunks = get_structured_chunks()
    
    if not chunks:
        print("❌ No chunks found. Check your PDF path in chunking_engine.py")
        return

    print(f"📦 Creating Document objects for {len(chunks)} chunks...")
    documents = [
        Document(page_content=chunk['content'], metadata=chunk['metadata']) 
        for chunk in chunks
    ]

    print("🧠 Generating embeddings and building FAISS index (this may take a minute)...")
    vectorstore = FAISS.from_documents(documents, embeddings)

    print(f"💾 Saving index to '{INDEX_PATH}'...")
    vectorstore.save_local(INDEX_PATH)
    print("✅ Vector Database Ready!")

def search_compliance_rule(query, k=3):
    """Loads the index and performs a semantic search."""
    if not os.path.exists(INDEX_PATH):
        print(f"⚠️ Index not found at {INDEX_PATH}. Building it now...")
        build_vector_db()

    # Load the FAISS index (allow_dangerous_deserialization is required for local pkl files)
    vectorstore = FAISS.load_local(INDEX_PATH, embeddings, allow_dangerous_deserialization=True)
    
    print(f"\n🔍 Searching Policy for: '{query}'")
    # Using similarity_search_with_score to see the distance (lower is better)
    results_with_scores = vectorstore.similarity_search_with_score(query, k=k)
    
    print(f"Found {len(results_with_scores)} relevant matches:\n")
    
    for doc, score in results_with_scores:
        print(f"📌 [Rule ID: {doc.metadata.get('rule_id')}] | [Page: {doc.metadata.get('page_no')}]")
        print(f"📊 Confidence Score: {round(score, 4)}") # Lower score = higher similarity in FAISS
        print(f"📝 Content: {doc.page_content[:300]}...") # Print first 300 chars
        print("-" * 50)

if __name__ == "__main__":
    # If the folder doesn't exist, build it.
    if not os.path.exists(INDEX_PATH):
        build_vector_db()
    
    # Run the Test case
    search_compliance_rule("What are the KYC requirements for a high-risk customer?")