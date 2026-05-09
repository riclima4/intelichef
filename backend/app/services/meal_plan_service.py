from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.meal_plan import MealPlan, MealPlanRecipe
from datetime import date

class MealPlanService:
    @staticmethod
    async def get_meal_plans(db: AsyncSession, user_id: int) -> List[MealPlan]:
        result = await db.execute(select(MealPlan).filter(MealPlan.user_id == user_id))
        return result.scalars().all()

    @staticmethod
    async def create_meal_plan(
        db: AsyncSession, 
        user_id: int, 
        title: str, 
        start_date: date, 
        end_date: date
    ) -> MealPlan:
        db_meal_plan = MealPlan(
            user_id=user_id, 
            title=title, 
            start_date=start_date, 
            end_date=end_date
        )
        db.add(db_meal_plan)
        await db.commit()
        await db.refresh(db_meal_plan)
        return db_meal_plan

    @staticmethod
    async def add_recipe_to_meal_plan(
        db: AsyncSession,
        meal_plan_id: int,
        recipe_id: int,
        day: date,
        meal_type: str
    ) -> MealPlanRecipe:
        db_meal_recipe = MealPlanRecipe(
            meal_plan_id=meal_plan_id,
            recipe_id=recipe_id,
            day=day,
            meal_type=meal_type
        )
        db.add(db_meal_recipe)
        await db.commit()
        await db.refresh(db_meal_recipe)
        return db_meal_recipe
