# API route handlers
from app.routers.recipes import router as recipes_router
from app.routers.users import router as users_router
from app.routers.meal_plans import router as meal_plans_router

__all__ = ["recipes_router", "users_router", "meal_plans_router"]
