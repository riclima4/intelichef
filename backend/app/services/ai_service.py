from typing import List
from app.core.config import settings

class AIService:
    """Service for AI-related operations like recipe generation and recommendations."""
    
    @staticmethod
    async def generate_recipe_suggestion(prompt: str) -> str:
        """Generate a recipe suggestion based on a user prompt."""
        from app.services.llm_service import llm_service
        
        # Use LLMService to get a structured response, then return the title and summary
        response = await llm_service.get_recipe_response(user_input=prompt)
        if response.title == "Recipe Not Found":
            return "I couldn't find a specific recipe for that, but try asking for something more common!"
        
        return f"How about {response.title}? It features {', '.join(response.ingredients[:3])} and more!"

    @staticmethod
    async def get_recipe_recommendations(user_id: int) -> List[str]:
        """Get personalized recipe recommendations for a user."""
        # For now, return a fixed list or fetch random ones from the DB
        # In a real system, this would analyze user preferences or history
        return [
            "Mediterranean Quinoa Salad",
            "Slow-Cooker Beef Stew",
            "Spicy Avocado Toast with Poached Egg"
        ]
