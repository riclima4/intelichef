from typing import List, Optional
from pydantic import BaseModel, ConfigDict
from datetime import date, datetime

class MealPlanRecipeBase(BaseModel):
    recipe_id: int
    day: date
    meal_type: str

class MealPlanRecipeCreate(MealPlanRecipeBase):
    pass

class MealPlanRecipeResponse(MealPlanRecipeBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)

class MealPlanBase(BaseModel):
    title: str
    start_date: date
    end_date: date

class MealPlanCreate(MealPlanBase):
    pass

class MealPlanResponse(MealPlanBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    meals: List[MealPlanRecipeResponse] = []

    model_config = ConfigDict(from_attributes=True)
