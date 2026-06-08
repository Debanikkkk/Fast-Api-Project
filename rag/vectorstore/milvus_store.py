from pymilvus import connections
from langchain_milvus import Milvus

from rag.embeddings.huggingface_embeddings import (
    get_embedding_model
)

# Module-level connection to keep it alive
_connection_pool = {}

def get_vector_store(collection_name="iso27001_test"):
    """Get or create a vector store connection"""
    # Keep the connection alive at module level
    if "default" not in _connection_pool:
        connections.connect(
            alias="default",
            host="127.0.0.1",
            port=19530,
            timeout=60
        )
        _connection_pool["default"] = True
    
    embeddings = get_embedding_model()

    return Milvus(
        embedding_function=embeddings,
        collection_name=collection_name,
        connection_args={
            "host": "127.0.0.1",
            "port": 19530
        }
    )