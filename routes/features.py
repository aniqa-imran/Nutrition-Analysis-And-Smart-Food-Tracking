from flask import Blueprint, render_template, redirect, url_for, session, request, flash
from datetime import date
from database.extensions import db
from models.models import User, Meal, WaterLog


features = Blueprint("features", __name__)


# =========================================================
# LOGIN CHECK
# =========================================================

def login_required():
    return "user_id" in session


# =========================================================
# AI RECOMMENDATIONS
# =========================================================

@features.route("/recommendations")
def recommendations():

    if not login_required():
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    today = date.today()

    meals = Meal.query.filter_by(
        user_id=user_id,
        date=today
    ).all()

    total_calories = sum(
        meal.calories or 0 for meal in meals
    )

    total_protein = sum(
        meal.protein or 0 for meal in meals
    )

    total_carbs = sum(
        meal.carbs or 0 for meal in meals
    )

    total_fat = sum(
        meal.fat or 0 for meal in meals
    )

    recommendations_list = []

    if total_protein < 60:
        recommendations_list.append({
            "icon": "🥩",
            "title": "Increase Protein",
            "text": "Add eggs, chicken, Greek yogurt, lentils or beans to your meals."
        })

    if total_calories < 1200:
        recommendations_list.append({
            "icon": "🔥",
            "title": "Eat Enough Calories",
            "text": "Your calorie intake is still low today. Consider adding a balanced meal."
        })

    if total_carbs < 100:
        recommendations_list.append({
            "icon": "🍞",
            "title": "Add Healthy Carbohydrates",
            "text": "Try whole grains, oats, brown rice, fruits or potatoes."
        })

    if total_fat < 30:
        recommendations_list.append({
            "icon": "🥑",
            "title": "Add Healthy Fats",
            "text": "Include avocado, nuts, seeds or healthy cooking oils."
        })

    if not recommendations_list:
        recommendations_list.append({
            "icon": "🎉",
            "title": "Great Job!",
            "text": "Your nutrition intake is looking balanced today. Keep it up!"
        })

    return render_template(
        "recommendations.html",
        user_name=session.get("user_name", "User"),
        total_calories=total_calories,
        total_protein=total_protein,
        total_carbs=total_carbs,
        total_fat=total_fat,
        recommendations=recommendations_list
    )


# =========================================================
# WATER TRACKER
# =========================================================

@features.route("/water")
def water_tracker():

    if not login_required():
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    today = date.today()

    water_logs = WaterLog.query.filter_by(
        user_id=user_id,
        date=today
    ).order_by(
        WaterLog.id.desc()
    ).all()

    total_water = sum(
        water.amount_ml or 0
        for water in water_logs
    )

    return render_template(
        "water.html",
        user_name=session.get("user_name", "User"),
        water_logs=water_logs,
        total_water=total_water
    )


@features.route("/water/add", methods=["POST"])
def add_water():

    if not login_required():
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    try:
        amount = float(request.form.get("amount", 0))

        if amount <= 0:
            flash("Please enter a valid water amount.", "error")
            return redirect(url_for("features.water_tracker"))

        water = WaterLog(
            user_id=user_id,
            date=date.today(),
            amount_ml=amount
        )

        db.session.add(water)
        db.session.commit()

        flash(
            f"{int(amount)} ml of water added successfully! 💧",
            "success"
        )

    except (ValueError, TypeError):
        flash("Please enter a valid number.", "error")

    return redirect(url_for("features.water_tracker"))


@features.route("/water/delete/<int:water_id>", methods=["POST"])
def delete_water(water_id):

    if not login_required():
        return redirect(url_for("auth.login"))

    water = WaterLog.query.filter_by(
        id=water_id,
        user_id=session["user_id"]
    ).first()

    if water:
        db.session.delete(water)
        db.session.commit()
        flash("Water entry removed.", "success")

    return redirect(url_for("features.water_tracker"))


# =========================================================
# PROFILE
# =========================================================

@features.route("/profile")
def profile():

    if not login_required():
        return redirect(url_for("auth.login"))

    user = User.query.get(session["user_id"])

    if not user:
        session.clear()
        return redirect(url_for("auth.login"))

    return render_template(
        "profile.html",
        user=user,
        user_name=session.get("user_name", "User")
    )


@features.route("/profile/update", methods=["POST"])
def update_profile():

    if not login_required():
        return redirect(url_for("auth.login"))

    user = User.query.get(session["user_id"])

    if not user:
        session.clear()
        return redirect(url_for("auth.login"))

    name = request.form.get("name", "").strip()

    if name:
        # Update only if the model contains a name field
        if hasattr(user, "name"):
            user.name = name
        elif hasattr(user, "username"):
            user.username = name

        session["user_name"] = name

    db.session.commit()

    flash("Profile updated successfully! ✅", "success")

    return redirect(url_for("features.profile"))