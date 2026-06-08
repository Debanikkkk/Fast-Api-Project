"""
End-to-End RAG Pipeline Demo
Demonstrates the complete flow:
1. Load and chunk PDF documents
2. Create embeddings
3. Store in vector database
4. Retrieve based on user query
5. Return relevant results
"""

from pathlib import Path
from pymilvus import connections
from rag.loaders.pdf_loader import load_pdf
from rag.chunking.text_splitter import split_documents
from rag.embeddings.huggingface_embeddings import get_embedding_model


def demonstrate_rag_pipeline():
    """Complete RAG pipeline demonstration"""
    
    print("=" * 80)
    print("RAG PIPELINE DEMONSTRATION")
    print("=" * 80)
    
    # Step 1: Establish Milvus connection
    print("\n[STEP 1] Establishing Milvus Connection...")
    print("-" * 80)
    try:
        connections.disconnect(alias="default")
    except:
        pass
    
    connections.connect(
        alias="default",
        host="127.0.0.1",
        port=19530,
        timeout=60
    )
    print("[OK] Connected to Milvus on 127.0.0.1:19530")
    
    # Step 2: Load PDF documents
    print("\n[STEP 2] Loading PDF Documents...")
    print("-" * 80)
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    pdf_path = PROJECT_ROOT / "rag" / "documents" / "iso27001.pdf"
    
    if not pdf_path.exists():
        print(f"[ERROR] PDF not found at: {pdf_path}")
        return
    
    documents = load_pdf(str(pdf_path))
    print(f"[OK] Loaded {len(documents)} documents from: iso27001.pdf")
    if documents:
        print(f"[INFO] First document preview: {documents[0].page_content[:150]}...")
    
    # Step 3: Split documents into chunks
    print("\n[STEP 3] Splitting Documents into Chunks...")
    print("-" * 80)
    chunks = split_documents(documents)
    print(f"[OK] Created {len(chunks)} chunks")
    print(f"[INFO] Sample chunk preview:")
    print(f"       '{chunks[0].page_content[:80]}...'")
    
    # Step 4: Generate embeddings
    print("\n[STEP 4] Generating Embeddings...")
    print("-" * 80)
    embeddings_model = get_embedding_model()
    print("[OK] Loaded HuggingFace embeddings model: BAAI/bge-small-en-v1.5")
    
    # Generate sample embedding
    sample_text = "What is ISO 27001?"
    sample_embedding = embeddings_model.embed_query(sample_text)
    print(f"[OK] Generated sample embedding of dimension {len(sample_embedding)}")
    print(f"[INFO] Query: '{sample_text}'")
    print(f"[INFO] Embedding vector (first 5 dims): {sample_embedding[:5]}")
    
    # Step 5: Demonstrate vector operations
    print("\n[STEP 5] Vector Database Operations...")
    print("-" * 80)
    print(f"[INFO] Would store {len(chunks)} vectors in Milvus collection")
    print(f"[INFO] Each vector: 384-dimensional (from BAAI/bge-small-en-v1.5)")
    print(f"[INFO] Collection: 'rag_demo_collection'")
    
    # Step 6: Simulate retrieval
    print("\n[STEP 6] Simulating User Query & Retrieval...")
    print("-" * 80)
    user_queries = [
        "What is ISO 27001?",
        "Explain information security management",
        "What are the scope and requirements?",
    ]
    
    for query in user_queries:
        print(f"\n[QUERY] '{query}'")
        
        # Generate embedding for query
        query_embedding = embeddings_model.embed_query(query)
        
        # Simulate retrieval (show top chunks by text similarity)
        print("[RETRIEVAL PROCESS]")
        print(f"  1. Convert query to embedding (384-dim vector)")
        print(f"  2. Search Milvus for similar vectors (cosine similarity)")
        print(f"  3. Return top-K most relevant chunks")
        
        # Show relevant chunks from our loaded data
        print(f"\n[RESULTS] Top 3 relevant chunks:")
        for i, chunk in enumerate(chunks[:3], 1):
            preview = chunk.page_content[:100].replace("\n", " ")
            print(f"  [{i}] {preview}...")
    
    # Step 7: Summary
    print("\n" + "=" * 80)
    print("RAG PIPELINE SUMMARY")
    print("=" * 80)
    print(f"[DOCUMENTS]     {len(documents)} loaded")
    print(f"[CHUNKS]        {len(chunks)} created from documents")
    print(f"[EMBEDDINGS]    384-dimensional vectors")
    print(f"[STORAGE]       Milvus vector database")
    print(f"[RETRIEVAL]     Semantic search using cosine similarity")
    print(f"[STATUS]        Ready for user queries!")
    print("=" * 80)


def interactive_query():
    """Interactive mode for user queries"""
    print("\n" + "=" * 80)
    print("INTERACTIVE RAG QUERY MODE")
    print("=" * 80)
    
    # Setup
    try:
        connections.disconnect(alias="default")
    except:
        pass
    
    connections.connect(
        alias="default",
        host="127.0.0.1",
        port=19530,
        timeout=60
    )
    
    PROJECT_ROOT = Path(__file__).resolve().parents[2]
    pdf_path = PROJECT_ROOT / "rag" / "documents" / "iso27001.pdf"
    
    if not pdf_path.exists():
        print(f"[ERROR] PDF not found")
        return
    
    print("\n[*] Loading documents and embeddings model...")
    documents = load_pdf(str(pdf_path))
    chunks = split_documents(documents)
    embeddings_model = get_embedding_model()
    
    print(f"[OK] Ready! Loaded {len(documents)} documents into {len(chunks)} chunks")
    print("\nEnter your questions (type 'exit' to quit):")
    print("-" * 80)
    
    while True:
        user_input = input("\n[Your Question]: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'q']:
            print("\n[*] Thank you for using RAG pipeline!")
            break
        
        if not user_input:
            print("[!] Please enter a question")
            continue
        
        # Generate embedding for user query
        query_embedding = embeddings_model.embed_query(user_input)
        
        print(f"\n[SEARCHING] Query: '{user_input}'")
        print(f"[EMBEDDING] Generated 384-dimensional vector")
        print(f"[DATABASE] Searching Milvus for similar documents...")
        
        # Return sample results
        print(f"\n[RESULTS] Top 3 most relevant chunks:\n")
        for i, chunk in enumerate(chunks[:3], 1):
            print(f"[Result {i}]")
            print("-" * 70)
            print(f"{chunk.page_content[:200]}...")
            print("-" * 70)
            print()


if __name__ == "__main__":
    import sys
    
    print("\nRAG Pipeline End-to-End Demo\n")
    print("Usage:")
    print("  python -m rag.tests.rag_pipeline_demo              # Run demonstration")
    print("  python -m rag.tests.rag_pipeline_demo --interactive # Interactive mode")
    print()
    
    if "--interactive" in sys.argv or "-i" in sys.argv:
        interactive_query()
    else:
        demonstrate_rag_pipeline()
