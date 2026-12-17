"""Tests for the starter Recipe & Meal Planner."""

import json
import pytest
from recipe_utils import filter_by_category, load_config, load_recipes, search_by_name, search_by_ingredient, random_meal, scale_recipe


def test_search_by_name_finds_partial_match():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "chicken")
    assert result == [{"name": "Chicken Alfredo", "category": "Dinner"}]


def test_search_by_name_is_case_insensitive():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
    ]
    result = search_by_name(recipes, "SMOOTHIE")
    assert result == [{"name": "Berry Smoothie", "category": "Snack"}]


def test_search_by_name_returns_empty_list_when_no_match():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert search_by_name(recipes, "pizza") == []


def test_filter_by_category_returns_matching_recipes():
    recipes = [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Berry Smoothie", "category": "Snack"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]
    result = filter_by_category(recipes, "Dinner")
    assert result == [
        {"name": "Chicken Alfredo", "category": "Dinner"},
        {"name": "Tomato Pasta", "category": "Dinner"},
    ]


def test_filter_by_category_is_case_insensitive():
    recipes = [{"name": "Chicken Alfredo", "category": "Dinner"}]
    assert filter_by_category(recipes, "dinner") == [
        {"name": "Chicken Alfredo", "category": "Dinner"}
    ]


def test_load_config_reads_json(tmp_path):
    config_file = tmp_path / "config.json"
    config_file.write_text(
        json.dumps(
            {
                "app_title": "Test Planner",
                "recipe_file": "recipes.json",
                "default_servings": 2,
            }
        ),
        encoding="utf-8",
    )
    result = load_config(config_file)
    assert result["app_title"] == "Test Planner"
    assert result["default_servings"] == 2


def test_load_recipes_reads_json(tmp_path):
    recipe_file = tmp_path / "recipes.json"
    sample = [
        {
            "name": "Test Recipe",
            "category": "Lunch",
            "servings": 2,
            "prep_time": 5,
            "cook_time": 10,
            "ingredients": [],
        }
    ]
    recipe_file.write_text(json.dumps(sample), encoding="utf-8")
    assert load_recipes(recipe_file) == sample

def test_ingredient_search_match():
    recipes = load_recipes("recipes.json")
    results = search_by_ingredient(recipes, "chicken breast")
    assert any(r["name"] == "Chicken Alfredo" for r in results)


def test_ingredient_search_case_insensitive():
    recipes = load_recipes("recipes.json")
    assert search_by_ingredient(recipes, "CHICKEN") == \
        search_by_ingredient(recipes, "chicken")


def test_ingredient_search_partial():
    recipes = load_recipes("recipes.json")
    results = search_by_ingredient(recipes, "chick")
    assert len(results) > 0


def test_ingredient_search_no_match():
    recipes = load_recipes("recipes.json")
    assert search_by_ingredient(recipes, "xyz123") == []


def test_ingredient_search_empty():
    recipes = load_recipes("recipes.json")
    assert search_by_ingredient(recipes, "") == []

def test_random_meal_returns_valid_recipe():
    recipes = [
        {"name": "Chicken Alfredo"},
        {"name": "Turkey Taco Bowls"},
        {"name": "Veggie Omelet"},
    ]

    assert random_meal(recipes) in recipes


def test_random_meal_single_recipe():
    recipes = [{"name": "Chicken Alfredo"}]

    assert random_meal(recipes) == recipes[0]


def test_random_meal_empty_collection():
    assert random_meal([]) is None

def sample_recipe():
    return {
        "name": "Test Recipe",
        "servings": 4,
        "ingredients": [
            {
                "name": "rice",
                "quantity": 2,
                "unit": "cups"
            }
        ]
    }


def test_scale_recipe_double():
    result = scale_recipe(sample_recipe(), 8)

    assert result["servings"] == 8
    assert result["ingredients"][0]["quantity"] == 4


def test_scale_recipe_half():
    result = scale_recipe(sample_recipe(), 2)

    assert result["servings"] == 2
    assert result["ingredients"][0]["quantity"] == 1


def test_scale_recipe_same_servings():
    recipe = sample_recipe()

    assert scale_recipe(recipe, 4) == recipe


@pytest.mark.parametrize("servings", [0, -1, 2.5])
def test_scale_recipe_invalid_servings(servings):
    with pytest.raises(ValueError):
        scale_recipe(sample_recipe(), servings)


def test_scale_recipe_preserves_original():
    recipe = sample_recipe()

    scale_recipe(recipe, 8)

    assert recipe == sample_recipe()
