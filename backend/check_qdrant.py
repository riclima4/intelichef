from qdrant_client import QdrantClient

def check_qdrant():
    client = QdrantClient(url="http://localhost:6333")
    collection_name = "recipes"
    
    try:
        collections = client.get_collections()
        print(f"Collections: {[c.name for c in collections.collections]}")
        
        if any(c.name == collection_name for c in collections.collections):
            count = client.count(collection_name)
            print(f"Count in '{collection_name}': {count}")
            
            # Scroll to get some samples
            scroll_res = client.scroll(collection_name, limit=5)
            points = scroll_res[0]
            
            print("\nSample payloads:")
            for i, p in enumerate(points):
                print(f"--- Sample {i+1} ---")
                print(p.payload)
        else:
            print(f"Collection '{collection_name}' does not exist.")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_qdrant()
