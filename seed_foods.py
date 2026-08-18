from app import app
from database.extensions import db
from models.models import Food


foods = [
    {
        "name": "Chicken Breast",
        "calories": 165,
        "protein": 31,
        "carbs": 0,
        "fat": 3.6,
        "fiber": 0
    },
    {
        "name": "Boiled Egg",
        "calories": 155,
        "protein": 13,
        "carbs": 1.1,
        "fat": 11,
        "fiber": 0
    },
    {
        "name": "White Rice",
        "calories": 130,
        "protein": 2.7,
        "carbs": 28,
        "fat": 0.3,
        "fiber": 0.4
    },
    {
        "name": "Banana",
        "calories": 89,
        "protein": 1.1,
        "carbs": 22.8,
        "fat": 0.3,
        "fiber": 2.6
    },
    {
        "name": "Apple",
        "calories": 52,
        "protein": 0.3,
        "carbs": 14,
        "fat": 0.2,
        "fiber": 2.4
    },
    {
        "name": "Milk",
        "calories": 61,
        "protein": 3.2,
        "carbs": 4.8,
        "fat": 3.3,
        "fiber": 0
    },
    {
        "name": "Oats",
        "calories": 389,
        "protein": 16.9,
        "carbs": 66.3,
        "fat": 6.9,
        "fiber": 10.6
    },
    {
        "name": "Lentils",
        "calories": 116,
        "protein": 9,
        "carbs": 20,
        "fat": 0.4,
        "fiber": 7.9
    },
    {
        "name": "Yogurt",
        "calories": 59,
        "protein": 10,
        "carbs": 3.6,
        "fat": 0.4,
        "fiber": 0
    },
    {
        "name": "Whole Wheat Bread",
        "calories": 247,
        "protein": 13,
        "carbs": 41,
        "fat": 4.2,
        "fiber": 6
    }
]


with app.app_context():

    added = 0

    for item in foods:

        existing = Food.query.filter_by(
            name=item["name"]
        ).first()

        if existing:
            continue

        food = Food(**item)

        db.session.add(food)

        added += 1

    db.session.commit()

    print(f"Successfully added {added} foods.")