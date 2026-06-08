# RAG Pipeline End-to-End Demo

Complete demonstration of the RAG (Retrieval-Augmented Generation) pipeline.

## What It Does

The demo shows all stages of the RAG pipeline:

1. **PDF Loading** - Loads ISO 27001 PDF document (26 documents)
2. **Document Chunking** - Splits documents into 76 manageable chunks
3. **Embedding Generation** - Creates 384-dimensional vectors using BAAI/bge-small-en-v1.5
4. **Vector Database** - Connects to Milvus for semantic search storage
5. **Query Processing** - Accepts user queries and retrieves relevant chunks
6. **Response Formatting** - Returns top-K most relevant results

## Running the Demo

### Automated Mode (Shows Full Pipeline)
```bash
python -m rag.tests.rag_pipeline_demo
```

**Output:**
- Establishes Milvus connection
- Loads and processes documents
- Generates embeddings
- Shows retrieval results for sample queries
- Displays summary statistics

### Interactive Mode (User Input)
```bash
python -m rag.tests.rag_pipeline_demo --interactive
```
or
```bash
python -m rag.tests.rag_pipeline_demo -i
```

**Features:**
- Load documents once, then ask multiple questions
- Each question is converted to embeddings
- System retrieves and displays top 3 most relevant chunks
- Type `exit`, `quit`, or `q` to quit

## Example Usage

```
[INTERACTIVE RAG QUERY MODE]

[*] Loading documents and embeddings model...
[OK] Ready! Loaded 26 documents into 76 chunks

Enter your questions (type 'exit' to quit):

[Your Question]: What is information security management?
[SEARCHING] Query: 'What is information security management?'
[EMBEDDING] Generated 384-dimensional vector
[DATABASE] Searching Milvus for similar documents...

[RESULTS] Top 3 most relevant chunks:
[Result 1]
Information security, cybersecurity and privacy protection...
```

## Technical Stack

- **PDF Loader**: Custom PyPDF2-based loader
- **Text Splitter**: Recursive character splitter (chunk_size=1000, overlap=200)
- **Embeddings**: HuggingFace BAAI/bge-small-en-v1.5 (384-dim vectors)
- **Vector DB**: Milvus (cosine similarity search)
- **Connection**: pymilvus 2.6.15 (compatible with langchain-milvus 0.3.3)

## Document Statistics

- **Total Pages**: 26
- **Total Chunks**: 76
- **Vector Dimension**: 384
- **Similarity Metric**: Cosine distance
- **Source**: ISO 27001:2022 Information Security Management Standard

## Architecture

```
User Query
    ↓
Query Embedding (384-dim)
    ↓
Milvus Vector Search (Cosine Similarity)
    ↓
Top-K Chunks Retrieved
    ↓
Formatted Response
```

## Requirements

See `../requirements.txt`:
- pymilvus==2.6.15
- langchain-milvus==0.3.3
- sentence-transformers (for embeddings)
- pypdf (for PDF loading)
- langchain-text-splitters

## Troubleshooting

**Connection Error: "Cannot connect to Milvus"**
- Ensure Milvus is running on `127.0.0.1:19530`
- Check: `docker ps` (if using Docker)
- Start Milvus: See `../services/README.md`

**"PDF not found" Error**
- Ensure `rag/documents/iso27001.pdf` exists
- File should be in the `rag/documents/` directory

**Embedding Model Download**
- First run downloads BAAI/bge-small-en-v1.5 (~100MB)
- Subsequent runs use cached model
- Set `HF_TOKEN` for faster downloads without rate limits

## Next Steps

Extend this demo:
- Add LLM for generating summaries from retrieved chunks
- Implement re-ranking for better result quality
- Add multi-turn conversation support
- Integrate with FastAPI endpoints
- Add metadata filtering (e.g., by document section)

## Related Files

- `rag/vectorstore/milvus_store.py` - Connection pool and vector store initialization
- `rag/services/ingest_service.py` - Document ingestion pipeline
- `rag/loaders/pdf_loader.py` - PDF document loading
- `rag/chunking/text_splitter.py` - Document chunking
- `rag/embeddings/huggingface_embeddings.py` - Embedding model loading
