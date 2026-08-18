from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from datetime import date

from database.extensions import db
from models.models import Food, Meal


meals = Blueprint("meals", __name__, url_prefix="/meals")


# ==========================================
# Meal Tracker Page
# ==========================================

@meals.route("/")
def meal_tracker():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    today_meals = Meal.query.filter_by(
        user_id=user_id,
        date=date.today()
    ).order_by(Meal.created_at.desc()).all()

    foods = Food.query.order_by(Food.name.asc()).all()

    return render_template(
        "meals.html",
        meals=today_meals,
        foods=foods
    )


# ==========================================
# Add Meal
# ==========================================

@meals.route("/add", methods=["POST"])
def add_meal():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    try:

        food_id = int(request.form.get("food_id"))
        meal_type = request.form.get("meal_type")
        quantity = float(request.form.get("quantity", 1))

        if quantity <= 0:
            flash("Quantity must be greater than zero.", "error")
            return redirect(url_for("meals.meal_tracker"))

        food = Food.query.get(food_id)

        if not food:
            flash("Selected food was not found.", "error")
            return redirect(url_for("meals.meal_tracker"))

        # Nutrition values are stored per 100g
        multiplier = quantity / 100

        meal = Meal(
            user_id=session["user_id"],
            food_id=food.id,
            meal_type=meal_type,
            quantity=quantity,
            calories=food.calories * multiplier,
            protein=food.protein * multiplier,
            carbs=food.carbs * multiplier,
            fat=food.fat * multiplier,
            date=date.today()
        )

        db.session.add(meal)
        db.session.commit()

        flash(
            f"{food.name} added to your {meal_type.lower()}.",
            "success"
        )

    except (ValueError, TypeError):

        flash(
            "Please enter valid meal information.",
            "error"
        )

    return redirect(url_for("meals.meal_tracker"))


# ==========================================
# Delete Meal
# ==========================================

@meals.route("/delete/<int:meal_id>", methods=["POST"])
def delete_meal(meal_id):

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    meal = Meal.query.filter_by(
        id=meal_id,
        user_id=session["user_id"]
    ).first_or_404()

    db.session.delete(meal)
    db.session.commit()

    flash(
        "Meal removed successfully.",
        "success"
    )

    return redirect(url_for("meals.meal_tracker"))