from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.database import get_db
from app.schemas.recipe import RecipeCreate, RecipeUpdate, RecipeResponse
from app.services.recipe_service import RecipeService

router = APIRouter(prefix="/recipes", tags=["recipes"])

@router.get("/", response_model=List[RecipeResponse])
async def read_recipes(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    return await RecipeService.get_recipes(db, skip=skip, limit=limit)

@router.get("/{recipe_id}", response_model=RecipeResponse)
async def read_recipe(recipe_id: int, db: AsyncSession = Depends(get_db)):
    db_recipe = await RecipeService.get_recipe(db, recipe_id=recipe_id)
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return db_recipe

@router.post("/", response_model=RecipeResponse, status_code=status.HTTP_201_CREATED)
async def create_recipe(recipe: RecipeCreate, db: AsyncSession = Depends(get_db)):
    return await RecipeService.create_recipe(db, recipe_in=recipe)

@router.put("/{recipe_id}", response_model=RecipeResponse)
async def update_recipe(recipe_id: int, recipe: RecipeUpdate, db: AsyncSession = Depends(get_db)):
    db_recipe = await RecipeService.get_recipe(db, recipe_id=recipe_id)
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return await RecipeService.update_recipe(db, db_recipe=db_recipe, recipe_in=recipe)

@router.delete("/{recipe_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_recipe(recipe_id: int, db: AsyncSession = Depends(get_db)):
    db_recipe = await RecipeService.get_recipe(db, recipe_id=recipe_id)
    if db_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    await RecipeService.delete_recipe(db, db_recipe=db_recipe)
    return None
