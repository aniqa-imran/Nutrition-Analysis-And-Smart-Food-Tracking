from flask import Flask, render_template, redirect, url_for, session, request, flash
from flask_cors import CORS
from datetime import date, timedelta
import os

from database.extensions import db
from models.models import User, Food, Meal, WaterLog

from routes.auth import auth
from routes.meals import meals
from routes.scanner import scanner
from routes.features import features


# =========================================================
# CREATE FLASK APP
# =========================================================

app = Flask(__name__)

app.secret_key = "nutritrack-ai-development-secret-key"

CORS(app)


# =========================================================
# DATABASE CONFIGURATION
# =========================================================

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

DATABASE_DIR = os.path.join(
    BASE_DIR,
    "database"
)

DATABASE_PATH = os.path.join(
    DATABASE_DIR,
    "nutritrack.db"
)

os.makedirs(DATABASE_DIR, exist_ok=True)

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + DATABASE_PATH
)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False


# =========================================================
# INITIALIZE DATABASE
# =========================================================

db.init_app(app)


# =========================================================
# REGISTER BLUEPRINTS
# =========================================================

app.register_blueprint(auth)
app.register_blueprint(meals)
app.register_blueprint(scanner)
app.register_blueprint(features)


# =========================================================
# HOME PAGE
# =========================================================

@app.route("/")
def home():

    return render_template("index.html")


# =========================================================
# DASHBOARD
# =========================================================

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]
    today = date.today()

    # -----------------------------------------------------
    # TODAY'S MEALS
    # -----------------------------------------------------

    today_meals = Meal.query.filter_by(
        user_id=user_id,
        date=today
    ).order_by(
        Meal.created_at.desc()
    ).all()

    # -----------------------------------------------------
    # NUTRITION TOTALS
    # -----------------------------------------------------

    total_calories = sum(
        meal.calories or 0
        for meal in today_meals
    )

    total_protein = sum(
        meal.protein or 0
        for meal in today_meals
    )

    total_carbs = sum(
        meal.carbs or 0
        for meal in today_meals
    )

    total_fat = sum(
        meal.fat or 0
        for meal in today_meals
    )

    # -----------------------------------------------------
    # WATER
    # -----------------------------------------------------

    water_logs = WaterLog.query.filter_by(
        user_id=user_id,
        date=today
    ).all()

    total_water = sum(
        water.amount_ml or 0
        for water in water_logs
    )

    # -----------------------------------------------------
    # USER NAME
    # -----------------------------------------------------

    user_name = session.get(
        "user_name",
        "User"
    )

    return render_template(
        "dashboard.html",

        user_name=user_name,

        today_meals=today_meals,

        total_calories=total_calories,
        total_protein=total_protein,
        total_carbs=total_carbs,
        total_fat=total_fat,

        total_water=total_water
    )


# =========================================================
# NUTRITION ANALYTICS
# =========================================================

@app.route("/analytics")
def analytics():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    today = date.today()

    start_date = today - timedelta(days=6)

    meals = Meal.query.filter(
        Meal.user_id == user_id,
        Meal.date >= start_date,
        Meal.date <= today
    ).order_by(
        Meal.date.asc()
    ).all()

    # -----------------------------------------------------
    # TOTAL NUTRITION
    # -----------------------------------------------------

    total_calories = sum(
        meal.calories or 0
        for meal in meals
    )

    total_protein = sum(
        meal.protein or 0
        for meal in meals
    )

    total_carbs = sum(
        meal.carbs or 0
        for meal in meals
    )

    total_fat = sum(
        meal.fat or 0
        for meal in meals
    )

    # -----------------------------------------------------
    # DAILY DATA
    # -----------------------------------------------------

    daily_data = []

    for i in range(7):

        current_day = start_date + timedelta(days=i)

        day_meals = [
            meal
            for meal in meals
            if meal.date == current_day
        ]

        daily_data.append({

            "date": current_day.strftime("%b %d"),

            "calories": round(
                sum(
                    meal.calories or 0
                    for meal in day_meals
                ),
                1
            ),

            "protein": round(
                sum(
                    meal.protein or 0
                    for meal in day_meals
                ),
                1
            ),

            "carbs": round(
                sum(
                    meal.carbs or 0
                    for meal in day_meals
                ),
                1
            ),

            "fat": round(
                sum(
                    meal.fat or 0
                    for meal in day_meals
                ),
                1
            )
        })

    # -----------------------------------------------------
    # GOALS
    # -----------------------------------------------------

    calorie_goal = 2000
    protein_goal = 120
    carbs_goal = 250
    fat_goal = 70

    calorie_percent = min(
        round(
            (total_calories / calorie_goal) * 100
        ),
        100
    )

    protein_percent = min(
        round(
            (total_protein / protein_goal) * 100
        ),
        100
    )

    carbs_percent = min(
        round(
            (total_carbs / carbs_goal) * 100
        ),
        100
    )

    fat_percent = min(
        round(
            (total_fat / fat_goal) * 100
        ),
        100
    )

    return render_template(
        "analytics.html",

        user_name=session.get(
            "user_name",
            "User"
        ),

        total_calories=total_calories,
        total_protein=total_protein,
        total_carbs=total_carbs,
        total_fat=total_fat,

        calorie_percent=calorie_percent,
        protein_percent=protein_percent,
        carbs_percent=carbs_percent,
        fat_percent=fat_percent,

        daily_data=daily_data
    )


# =========================================================
# AI RECOMMENDATIONS
# =========================================================

@app.route("/recommendations")
def recommendations():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    user_id = session["user_id"]

    today = date.today()

    today_meals = Meal.query.filter_by(
        user_id=user_id,
        date=today
    ).all()

    total_calories = sum(
        meal.calories or 0
        for meal in today_meals
    )

    total_protein = sum(
        meal.protein or 0
        for meal in today_meals
    )

    total_carbs = sum(
        meal.carbs or 0
        for meal in today_meals
    )

    total_fat = sum(
        meal.fat or 0
        for meal in today_meals
    )

    recommendations_list = []

    if total_protein < 120:

        recommendations_list.append({

            "icon": "🥩",

            "title": "Increase Protein",

            "text":
                "Add eggs, chicken, fish, lentils, beans "
                "or Greek yogurt to your meals."

        })

    if total_carbs < 150:

        recommendations_list.append({

            "icon": "🍞",

            "title": "Add Healthy Carbohydrates",

            "text":
                "Include whole grains, oats, brown rice, "
                "fruits or potatoes for balanced energy."

        })

    if total_fat < 50:

        recommendations_list.append({

            "icon": "🥑",

            "title": "Add Healthy Fats",

            "text":
                "Try nuts, seeds, avocado or healthy "
                "cooking oils in moderate amounts."

        })

    if total_calories < 1500:

        recommendations_list.append({

            "icon": "🍽️",

            "title": "Your Calorie Intake Is Low",

            "text":
                "Make sure you are eating balanced meals "
                "throughout the day."

        })

    recommendations_list.append({

        "icon": "💧",

        "title": "Stay Hydrated",

        "text":
            "Drink water regularly throughout the day "
            "and keep your body hydrated."

    })

    recommendations_list.append({

        "icon": "🥗",

        "title": "Eat More Vegetables",

        "text":
            "Add vegetables and salads to lunch and "
            "dinner for more vitamins and minerals."

    })

    return render_template(

        "recommendations.html",

        user_name=session.get(
            "user_name",
            "User"
        ),

        total_calories=total_calories,

        total_protein=total_protein,

        total_carbs=total_carbs,

        total_fat=total_fat,

        recommendations=recommendations_list

    )


# =========================================================
# WATER TRACKER
# =========================================================

@app.route(
    "/water",
    methods=["GET", "POST"]
)
def water_tracker():

    # -----------------------------------------------------
    # LOGIN CHECK
    # -----------------------------------------------------

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    user_id = session["user_id"]

    today = date.today()


    # -----------------------------------------------------
    # ADD WATER
    # -----------------------------------------------------

    if request.method == "POST":

        # Accept different possible input names
        amount = request.form.get(
            "amount_ml"
        )

        if not amount:

            amount = request.form.get(
                "water_amount"
            )

        if not amount:

            amount = request.form.get(
                "amount"
            )


        # -------------------------------------------------
        # VALIDATE INPUT
        # -------------------------------------------------

        try:

            amount = float(amount)

        except (TypeError, ValueError):

            flash(
                "Please enter a valid water amount.",
                "error"
            )

            return redirect(
                url_for("water_tracker")
            )


        if amount <= 0:

            flash(
                "Water amount must be greater than 0.",
                "error"
            )

            return redirect(
                url_for("water_tracker")
            )


        # -------------------------------------------------
        # SAVE WATER
        # -------------------------------------------------

        water_log = WaterLog(

            user_id=user_id,

            date=today,

            amount_ml=amount

        )

        db.session.add(water_log)

        db.session.commit()


        flash(
            f"{amount:.0f} ml of water added successfully! 💧",
            "success"
        )


        return redirect(
            url_for("water_tracker")
        )


    # -----------------------------------------------------
    # GET TODAY'S WATER
    # -----------------------------------------------------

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


    water_goal = 2000


    water_percent = min(

        round(
            (total_water / water_goal) * 100
        ),

        100

    )


    remaining_water = max(

        water_goal - total_water,

        0

    )


    # -----------------------------------------------------
    # RENDER WATER PAGE
    # -----------------------------------------------------

    return render_template(

        "water.html",

        user_name=session.get(
            "user_name",
            "User"
        ),

        water_logs=water_logs,

        total_water=total_water,

        water_goal=water_goal,

        water_percent=water_percent,

        remaining_water=remaining_water

    )


# =========================================================
# DELETE WATER ENTRY
# =========================================================

@app.route(
    "/water/delete/<int:water_id>",
    methods=["POST"]
)
def delete_water(water_id):

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )


    water_log = WaterLog.query.filter_by(

        id=water_id,

        user_id=session["user_id"]

    ).first()


    if water_log:

        db.session.delete(
            water_log
        )

        db.session.commit()

        flash(
            "Water entry deleted successfully.",
            "success"
        )

    else:

        flash(
            "Water entry not found.",
            "error"
        )


    return redirect(
        url_for("water_tracker")
    )


# =========================================================
# API HEALTH CHECK
# =========================================================

@app.route("/api/health")
def health_check():

    return {

        "status": "success",

        "message":
            "NutriTrack AI backend is running!"

    }


# =========================================================
# CREATE DATABASE TABLES
# =========================================================

with app.app_context():

    db.create_all()


# =========================================================
# RUN APPLICATION
# =========================================================

if __name__ == "__main__":

    app.run(

        debug=True,

        host="127.0.0.1",

        port=5000

    )