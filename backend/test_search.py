from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

def test_search():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    client = QdrantClient(url="http://localhost:6333")
    collection_name = "recipes"
    
    query = "Master Recipe for Chicken Stock" # Example query
    print(f"Query: {query}")
    
    query_vector = model.encode(query).tolist()
    
    results = client.search(
        collection_name=collection_name,
        query_vector=query_vector,
        limit=5
    )
    
    print("\nSearch Results:")
    for i, hit in enumerate(results):
        print(f"--- Result {i+1} (Score: {hit.score:.4f}) ---")
        print(hit.payload.get("text", "")[:500] + "...")

if __name__ == "__main__":
    test_search()
