from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.recipe import Recipe
from app.schemas.recipe import RecipeCreate, RecipeUpdate

class RecipeService:
    @staticmethod
    async def get_recipes(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Recipe]:
        result = await db.execute(select(Recipe).offset(skip).limit(limit))
        return result.scalars().all()

    @staticmethod
    async def get_recipe(db: AsyncSession, recipe_id: int) -> Optional[Recipe]:
        result = await db.execute(select(Recipe).filter(Recipe.id == recipe_id))
        return result.scalar_one_or_none()

    @staticmethod
    async def create_recipe(db: AsyncSession, recipe_in: RecipeCreate) -> Recipe:
        db_recipe = Recipe(**recipe_in.model_dump())
        db.add(db_recipe)
        await db.commit()
        await db.refresh(db_recipe)
        return db_recipe

    @staticmethod
    async def update_recipe(db: AsyncSession, db_recipe: Recipe, recipe_in: RecipeUpdate) -> Recipe:
        recipe_data = recipe_in.model_dump(exclude_unset=True)
        for field, value in recipe_data.items():
            setattr(db_recipe, field, value)
        db.add(db_recipe)
        await db.commit()
        await db.refresh(db_recipe)
        return db_recipe

    @staticmethod
    async def delete_recipe(db: AsyncSession, db_recipe: Recipe) -> None:
        await db.delete(db_recipe)
        await db.commit()
