from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String, Text, Integer
from app.models.base import Base

class Recipe(Base):
    __tablename__ = "recipes"

    title: Mapped[str] = mapped_column(String(255), index=True, nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    instructions: Mapped[str] = mapped_column(Text, nullable=False)
    cooking_time: Mapped[int] = mapped_column(Integer, nullable=True)  # in minutes
    servings: Mapped[int] = mapped_column(Integer, nullable=True)
    difficulty: Mapped[str] = mapped_column(String(50), nullable=True)
    image_url: Mapped[str] = mapped_column(String(500), nullable=True)

    ingredients: Mapped[list["Ingredient"]] = relationship(
        "Ingredient", secondary="recipe_ingredients", back_populates="recipes"
    )
