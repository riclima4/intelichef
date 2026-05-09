from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.meal_plan import MealPlanCreate, MealPlanResponse, MealPlanRecipeCreate, MealPlanRecipeResponse
from app.services.meal_plan_service import MealPlanService

router = APIRouter(prefix="/meal-plans", tags=["meal-plans"])

@router.get("/", response_model=List[MealPlanResponse])
async def read_meal_plans(user_id: int, db: AsyncSession = Depends(get_db)):
    return await MealPlanService.get_meal_plans(db, user_id=user_id)

@router.post("/", response_model=MealPlanResponse, status_code=status.HTTP_201_CREATED)
async def create_meal_plan(user_id: int, meal_plan: MealPlanCreate, db: AsyncSession = Depends(get_db)):
    return await MealPlanService.create_meal_plan(
        db, 
        user_id=user_id, 
        title=meal_plan.title, 
        start_date=meal_plan.start_date, 
        end_date=meal_plan.end_date
    )

@router.post("/{meal_plan_id}/meals", response_model=MealPlanRecipeResponse)
async def add_meal_to_plan(
    meal_plan_id: int, 
    meal: MealPlanRecipeCreate, 
    db: AsyncSession = Depends(get_db)
):
    return await MealPlanService.add_recipe_to_meal_plan(
        db,
        meal_plan_id=meal_plan_id,
        recipe_id=meal.recipe_id,
        day=meal.day,
        meal_type=meal.meal_type
    )
