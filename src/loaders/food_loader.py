"""
Food dataset loader.

Responsible for loading the dataset and converting it into
validated FoodItem objects.
"""

from __future__ import annotations

import json
from pathlib import Path

from pydantic import ValidationError

from src.config import FOOD_DATASET_PATH
from src.logger import logger
from src.models.schemas import FoodItem


class FoodDataLoader:
    """
    Loads the food dataset into validated FoodItem objects.
    """

    def __init__(self, dataset_path: Path = FOOD_DATASET_PATH):

        self.dataset_path = dataset_path

    # --------------------------------------------------------
    # Load raw JSON
    # --------------------------------------------------------

    def load_raw_data(self) -> list[dict]:
        """
        Load the raw JSON dataset.
        """

        logger.info(f"Loading dataset: {self.dataset_path}")

        try:

            with open(
                self.dataset_path,
                "r",
                encoding="utf-8",
            ) as file:

                data = json.load(file)

            logger.info(f"Loaded {len(data)} raw food records.")

            return data

        except FileNotFoundError:

            logger.exception("Dataset file not found.")
            raise

        except json.JSONDecodeError:

            logger.exception("Invalid JSON dataset.")
            raise

    # --------------------------------------------------------
    # Convert dictionaries into FoodItem objects
    # --------------------------------------------------------

    def parse_food_items(
        self,
        raw_data: list[dict],
    ) -> list[FoodItem]:
        """
        Parse raw dictionaries into FoodItem models.
        """

        food_items: list[FoodItem] = []

        for index, item in enumerate(raw_data, start=1):

            try:

                food = FoodItem(**item)

                food_items.append(food)

            except ValidationError as error:

                logger.warning(
                    f"Skipping invalid record #{index}: {error}"
                )

        logger.info(
            "Parsed %d/%d food items successfully.",
            len(food_items),
            len(raw_data),
        )

        return food_items

    # --------------------------------------------------------
    # Public API
    # --------------------------------------------------------

    def load_food_items(self) -> list[FoodItem]:
        """
        Load and parse the complete dataset.
        """

        raw_data = self.load_raw_data()

        return self.parse_food_items(raw_data)