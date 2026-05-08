import os
from typing import List
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from app.core.config import settings

class SearchService:
    def __init__(self):
        self.model_name = settings.embedding_model_name
        self.qdrant_url = settings.qdrant_url
        self.collection_name = settings.qdrant_collection_name
        
        # Initialize clients
        import pkg_resources
        q_version = pkg_resources.get_distribution("qdrant-client").version
        print(f"Loading embedding model: {self.model_name}")
        print(f"Qdrant Client Version: {q_version}")
        self.model = SentenceTransformer(self.model_name)
        self.qdrant = QdrantClient(url=self.qdrant_url)

    async def search(self, query: str, limit: int = 10) -> List[str]:
        """
        1. Generate embedding for query
        2. Retrieve top N relevant chunks from Qdrant
        3. Return list of text chunks as context
        """
        try:
            # Generate embedding
            query_vector = self.model.encode(query).tolist()
            
            # Search Qdrant
            search_result = self.qdrant.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                limit=limit
            )
            
            # Extract text from payload
            context_chunks = [hit.payload.get("text", "") for hit in search_result if hit.payload]
            
            return context_chunks
        except Exception as e:
            print(f"Error during vector search: {str(e)}")
            return []

search_service = SearchService()
