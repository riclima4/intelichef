import uuid
from app.schemas.chat import ChatRequest, ChatResponse, RecipeResponse
from app.services.llm_service import llm_service
from app.services.search_service import search_service

class ChatService:
    async def get_chat_response(self, request: ChatRequest) -> ChatResponse:
        """
        Generate a structured AI response using Mistral and RAG context from Qdrant.
        """
        try:
            # 1. Retrieve context from Qdrant
            context_chunks = await search_service.search(request.message)
            context_str = "\n\n".join(context_chunks) if context_chunks else "No relevant context found."

            # 2. Call the LLM service with the retrieved context
            structured_recipe = await llm_service.get_recipe_response(
                user_input=request.message, 
                context=context_str
            )
            
            # Formulate the plain text summary for the main content field
            if not structured_recipe or structured_recipe.title == "Recipe Not Found":
                content_summary = "I'm sorry, but I don't have information about that specific recipe in my database. Feel free to ask about something else!"
                recipe_data = None
            else:
                content_summary = (
                    f"I've found a great recipe for {structured_recipe.title}! "
                    f"It takes about {structured_recipe.cook_time or 'a few minutes'} to prepare. "
                    "You can see the full ingredients and instructions below."
                )
                recipe_data = RecipeResponse(
                    title=structured_recipe.title,
                    ingredients=structured_recipe.ingredients,
                    instructions=structured_recipe.instructions,
                    cook_time=structured_recipe.cook_time
                )

            return ChatResponse(
                id=str(uuid.uuid4()),
                content=content_summary,
                recipe=recipe_data
            )
        except Exception as e:
            # Fallback/Error response
            return ChatResponse(
                id=str(uuid.uuid4()),
                content=f"I'm sorry, I encountered an error while cooking up your response: {str(e)}"
            )

chat_service = ChatService()
