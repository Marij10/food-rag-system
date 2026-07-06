from src.loaders.food_loader import FoodDataLoader

loader = FoodDataLoader()

foods = loader.load_food_items()

food = foods[0]

print(f"\nLoaded {len(foods)} foods.\n")

print("=" * 60)
print("FIRST FOOD")
print("=" * 60)

print(f"Name       : {food.food_name}")
print(f"Cuisine    : {food.cuisine_type}")
print(f"Calories   : {food.food_calories_per_serving}")
print(f"Cooking    : {food.cooking_method}")

print("\nTaste Profile")
print("-" * 60)
print(food.taste_profile)

print("\nSearchable Text")
print("-" * 60)
print(food.searchable_text)