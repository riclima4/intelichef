from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Date, Integer
from app.models.base import Base
from datetime import date

class MealPlan(Base):
    __tablename__ = "meal_plans"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    start_date: Mapped[date] = mapped_column(Date, nullable=False)
    end_date: Mapped[date] = mapped_column(Date, nullable=False)

    user: Mapped["User"] = relationship("User")
    meals: Mapped[list["MealPlanRecipe"]] = relationship("MealPlanRecipe", back_populates="meal_plan")

class MealPlanRecipe(Base):
    __tablename__ = "meal_plan_recipes"

    meal_plan_id: Mapped[int] = mapped_column(ForeignKey("meal_plans.id"), nullable=False)
    recipe_id: Mapped[int] = mapped_column(ForeignKey("recipes.id"), nullable=False)
    day: Mapped[date] = mapped_column(Date, nullable=False)
    meal_type: Mapped[str] = mapped_column(String(50), nullable=False) # e.g., "Breakfast", "Lunch", "Dinner"

    meal_plan: Mapped["MealPlan"] = relationship("MealPlan", back_populates="meals")
    recipe: Mapped["Recipe"] = relationship("Recipe")
