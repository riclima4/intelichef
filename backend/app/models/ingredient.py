from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, ForeignKey, Float, Table, Column
from app.models.base import Base

# Association table for Recipe and Ingredient
recipe_ingredients = Table(
    "recipe_ingredients",
    Base.metadata,
    Column("recipe_id", ForeignKey("recipes.id"), primary_key=True),
    Column("ingredient_id", ForeignKey("ingredients.id"), primary_key=True),
    Column("quantity", String(100)), # e.g., "200g", "2 pieces"
)

class Ingredient(Base):
    __tablename__ = "ingredients"

    name: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=True) # e.g., "Vegetables", "Spices"
    
    recipes: Mapped[list["Recipe"]] = relationship(
        secondary=recipe_ingredients, back_populates="ingredients"
    )
