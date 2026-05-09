import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class RecipeAPIExtractor:
    """Extractor for fetching recipe data from external APIs."""
    
    def __init__(self, api_key: str, base_url: str):
        self.api_key = api_key
        self.base_url = base_url

    async def fetch_recipes(self, query: str, limit: int = 10) -> List[Dict[Any, Any]]:
        """Fetch recipes from the API based on a query."""
        import httpx
        logger.info(f"Fetching recipes for query: {query}")
        
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/search",
                    params={
                        "q": query,
                        "limit": limit,
                        "apiKey": self.api_key
                    },
                    timeout=10.0
                )
                response.raise_for_status()
                data = response.json()
                return data.get("recipes", [])
        except httpx.HTTPError as e:
            logger.error(f"API request failed: {str(e)}")
            return []
        except Exception as e:
            logger.error(f"An unexpected error occurred during extraction: {str(e)}")
            return []
