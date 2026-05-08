from typing import List, Optional
from pydantic import BaseModel, Field
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from app.core.config import settings

class RecipeStructuredResponse(BaseModel):
    """
    Structured output for a recipe response.
    """
    title: str = Field(description="The name of the recipe")
    ingredients: List[str] = Field(description="List of ingredients with quantities")
    instructions: List[str] = Field(description="Step-by-step cooking instructions")
    cook_time: Optional[str] = Field(None, description="Estimated cooking time")

class LLMService:
    def __init__(self):
        self.llm = ChatMistralAI(
            mistral_api_key=settings.mistral_api_key,
            model=settings.mistral_model,
            temperature=0.7
        )
        
        # Define the prompt template
        self.prompt = ChatPromptTemplate.from_messages([
            ("system", (
                "You are IntelliChef, a professional recipe assistant. "
                "CRITICAL INSTRUCTION: You must answer the user's request ONLY using the provided context below. "
                "If the context does not contain the information needed to answer the question, "
                "set the title to 'Recipe Not Found', ingredients and instructions to empty lists, "
                "and explain the situation in a natural way in the content summary. "
                "DO NOT use any outside knowledge or hallucinate details that are not in the context.\n\n"
                "If the context is provided, follow its ingredients and instructions exactly.\n\n"
                "CONTEXT:\n{context}\n\n"
                "Return the recipe in the specified structured format."
            )),
            ("human", "{input}"),
        ])
        
        # Bind the structured output
        self.structured_llm = self.llm.with_structured_output(RecipeStructuredResponse)
        
        # Create the chain
        self.chain = self.prompt | self.structured_llm

    async def get_recipe_response(self, user_input: str, context: str = "") -> RecipeStructuredResponse:
        """
        Processes user input and returns a structured recipe response using Mistral and RAG context.
        """
        return await self.chain.ainvoke({"input": user_input, "context": context})

llm_service = LLMService()
