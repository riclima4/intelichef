"""
IntelliChef — FastAPI Application Entry Point
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

app = FastAPI(
    title="IntelliChef API",
    description="AI-powered recipe recommendation and meal planning API",
    version="0.1.0",
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


from app.routers import chat, recipes, users, meal_plans

# Include routers
app.include_router(chat.router)
app.include_router(recipes.router)
app.include_router(users.router)
app.include_router(meal_plans.router)
