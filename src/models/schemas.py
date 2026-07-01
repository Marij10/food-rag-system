"""
Pydantic schemas for the Food RAG System.

These models define the structure of the food dataset and provide
automatic validation, type conversion, and computed properties.
"""

from __future__ import annotations

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    computed_field,
    field_validator,
)


# ============================================================
# Nutritional Information
# ============================================================

class NutritionalFactors(BaseModel):
    """
    Macronutrient information for a food item.
    """

    model_config = ConfigDict(extra="ignore")

    carbohydrates: str | None = None
    protein: str | None = None
    fat: str | None = None


# ============================================================
# Food Features
# ============================================================

class FoodFeatures(BaseModel):
    """
    Descriptive characteristics of a food item.
    """

    model_config = ConfigDict(extra="ignore")

    taste: str | None = None
    texture: str | None = None
    appearance: str | None = None
    preparation: str | None = None
    serving_type: str | None = None


# ============================================================
# Food Item
# ============================================================

class FoodItem(BaseModel):
    """
    Represents one food item in the dataset.
    """

    model_config = ConfigDict(
        validate_assignment=True,
        extra="ignore",
    )

    food_id: str

    food_name: str

    food_description: str = ""

    cuisine_type: str = "Unknown"

    cooking_method: str = ""

    food_calories_per_serving: int = 0

    food_ingredients: list[str] = Field(default_factory=list)

    food_health_benefits: str = ""

    food_nutritional_factors: NutritionalFactors = Field(
        default_factory=NutritionalFactors
    )

    food_features: FoodFeatures = Field(
        default_factory=FoodFeatures
    )

    # --------------------------------------------------------
    # Validators
    # --------------------------------------------------------

    @field_validator("food_id", mode="before")
    @classmethod
    def convert_food_id(cls, value):
        """
        Convert IDs to string.
        """
        return str(value)

    # --------------------------------------------------------
    # Computed Fields
    # --------------------------------------------------------

    @computed_field
    @property
    def taste_profile(self) -> str:
        """
        Returns a combined taste profile from food features.
        """

        values = []

        for value in self.food_features.model_dump().values():
            if value:
                values.append(value)

        return ", ".join(values)

    @computed_field
    @property
    def searchable_text(self) -> str:
        """
        Returns a clean text representation used for
        semantic embedding generation.
        """

        description = self.food_description.rstrip(" .")
        health_benefits = self.food_health_benefits.rstrip(" .")

        sections = [
            f"Name: {self.food_name}",
            f"Description: {description}",
            f"Cuisine: {self.cuisine_type}",
            f"Cooking Method: {self.cooking_method}",
            f"Ingredients: {', '.join(self.food_ingredients)}",
            f"Health Benefits: {health_benefits}",
            f"Taste: {self.taste_profile}",
        ]

        nutrition = self.food_nutritional_factors.model_dump()

        nutrition_parts = [
            f"{key}: {value}"
            for key, value in nutrition.items()
            if value
        ]

        if nutrition_parts:
            sections.append(
                f"Nutrition: {', '.join(nutrition_parts)}"
            )

        return ". ".join(
        section
        for section in sections
        if section and not section.endswith(": ")
    )