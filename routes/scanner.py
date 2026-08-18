from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from database.extensions import db
from models.models import Food, Meal

from datetime import date
import os

from werkzeug.utils import secure_filename

# =========================================================
# AI IMPORTS
# =========================================================

try:
    from transformers import pipeline

    print("Loading AI Food Recognition Model...")

    food_classifier = pipeline(
        "image-classification",
        model="nateraw/food"
    )

    AI_MODEL_READY = True

    print("AI Food Recognition Model Loaded Successfully!")

except Exception as e:

    print("AI MODEL ERROR:", e)

    food_classifier = None
    AI_MODEL_READY = False


# =========================================================
# BLUEPRINT
# =========================================================

scanner = Blueprint(
    "scanner",
    __name__,
    url_prefix="/scanner"
)


# =========================================================
# ALLOWED EXTENSIONS
# =========================================================

ALLOWED_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp"
}


def allowed_file(filename):

    return (
        "." in filename
        and
        filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )


# =========================================================
# NORMALIZE FOOD NAME
# =========================================================

def normalize_name(name):

    if not name:
        return ""

    return (
        name
        .lower()
        .replace("_", " ")
        .replace("-", " ")
        .strip()
    )


# =========================================================
# FOOD NAME MAPPINGS
# =========================================================

FOOD_MAPPINGS = {

    # Rice
    "fried rice": [
        "white rice",
        "rice"
    ],

    "rice": [
        "white rice",
        "rice"
    ],

    "risotto": [
        "white rice",
        "rice"
    ],

    "paella": [
        "white rice",
        "rice"
    ],

    # Chicken
    "chicken": [
        "chicken breast"
    ],

    "chicken breast": [
        "chicken breast"
    ],

    "grilled chicken": [
        "chicken breast"
    ],

    "chicken wings": [
        "chicken breast"
    ],

    "chicken curry": [
        "chicken breast"
    ],

    # Egg
    "omelette": [
        "boiled egg"
    ],

    "omelet": [
        "boiled egg"
    ],

    "eggs benedict": [
        "boiled egg"
    ],

    "deviled eggs": [
        "boiled egg"
    ],

    "egg": [
        "boiled egg"
    ],

    # Banana
    "banana": [
        "banana"
    ],

    # Apple
    "apple pie": [
        "apple"
    ],

    "apple": [
        "apple"
    ],

    # Yogurt
    "frozen yogurt": [
        "yogurt"
    ],

    "yogurt": [
        "yogurt"
    ],

    # Oats
    "oatmeal": [
        "oats"
    ],

    "oats": [
        "oats"
    ],

    # Lentils
    "lentil": [
        "lentils"
    ],

    "lentils": [
        "lentils"
    ],

    # Bread
    "bread": [
        "whole wheat bread"
    ],

    "garlic bread": [
        "whole wheat bread"
    ],

    "french toast": [
        "whole wheat bread"
    ],

    # Pizza
    "pizza": [
        "pizza"
    ],

    # Burger
    "hamburger": [
        "burger",
        "hamburger"
    ],

    # Fries
    "french fries": [
        "fries",
        "french fries"
    ],

    # Pasta
    "spaghetti": [
        "pasta"
    ],

    "lasagna": [
        "pasta"
    ],

    "ravioli": [
        "pasta"
    ],

    "macaroni and cheese": [
        "pasta"
    ]

}


# =========================================================
# FIND FOOD IN DATABASE
# =========================================================

def find_food_in_database(predicted_name):

    if not predicted_name:
        return None

    ai_name = normalize_name(
        predicted_name
    )

    foods = Food.query.all()

    # -----------------------------------------------------
    # 1. Direct match
    # -----------------------------------------------------

    for food in foods:

        database_name = normalize_name(
            food.name
        )

        if database_name == ai_name:
            return food

    # -----------------------------------------------------
    # 2. Partial match
    # -----------------------------------------------------

    for food in foods:

        database_name = normalize_name(
            food.name
        )

        if (
            database_name in ai_name
            or
            ai_name in database_name
        ):

            return food

    # -----------------------------------------------------
    # 3. Mapping match
    # -----------------------------------------------------

    possible_names = FOOD_MAPPINGS.get(
        ai_name,
        []
    )

    for possible_name in possible_names:

        possible_name = normalize_name(
            possible_name
        )

        for food in foods:

            database_name = normalize_name(
                food.name
            )

            if (
                possible_name == database_name
                or
                possible_name in database_name
                or
                database_name in possible_name
            ):

                return food

    return None


# =========================================================
# SCANNER PAGE
# =========================================================

@scanner.route("/")
def scanner_page():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "scanner.html",
        detected_food=None,
        confidence=0,
        detected_label=""
    )


# =========================================================
# ANALYZE FOOD IMAGE
# =========================================================

@scanner.route(
    "/analyze",
    methods=["POST"]
)
def analyze_food():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    # -----------------------------------------------------
    # GET IMAGE
    # -----------------------------------------------------

    image = request.files.get(
        "food_image"
    )

    if not image or image.filename == "":

        flash(
            "Please select a food image first.",
            "error"
        )

        return redirect(
            url_for("scanner.scanner_page")
        )

    # -----------------------------------------------------
    # VALIDATE FILE
    # -----------------------------------------------------

    filename = secure_filename(
        image.filename
    )

    if not allowed_file(filename):

        flash(
            "Only JPG, JPEG, PNG and WEBP images are allowed.",
            "error"
        )

        return redirect(
            url_for("scanner.scanner_page")
        )

    # -----------------------------------------------------
    # SAVE IMAGE
    # -----------------------------------------------------

    upload_folder = os.path.join(
        os.getcwd(),
        "uploads"
    )

    os.makedirs(
        upload_folder,
        exist_ok=True
    )

    image_path = os.path.join(
        upload_folder,
        filename
    )

    image.save(
        image_path
    )

    # =====================================================
    # CHECK AI MODEL
    # =====================================================

    if not AI_MODEL_READY:

        flash(
            "AI model is not available. "
            "Please restart the application.",
            "error"
        )

        return redirect(
            url_for("scanner.scanner_page")
        )

    # =====================================================
    # AI IMAGE RECOGNITION
    # =====================================================

    try:

        print("")
        print("=" * 60)
        print("AI FOOD SCAN STARTED")
        print("Image:", filename)
        print("=" * 60)

        predictions = food_classifier(
            image_path,
            top_k=10
        )

        print("")
        print("AI PREDICTIONS:")

        for prediction in predictions:

            print(
                prediction["label"],
                "->",
                round(
                    prediction["score"] * 100,
                    2
                ),
                "%"
            )

        print("")

        if not predictions:

            flash(
                "AI could not recognize this image. "
                "Please upload a clearer food image.",
                "error"
            )

            return redirect(
                url_for("scanner.scanner_page")
            )

        # -------------------------------------------------
        # FIND MATCHING FOOD
        # -------------------------------------------------

        detected_food = None
        confidence = 0
        detected_label = ""

        for prediction in predictions:

            label = prediction.get(
                "label",
                ""
            )

            score = float(
                prediction.get(
                    "score",
                    0
                )
            )

            food = find_food_in_database(
                label
            )

            if food:

                detected_food = food

                confidence = round(
                    score * 100,
                    1
                )

                detected_label = label

                print(
                    "MATCH FOUND:",
                    food.name
                )

                break

        # =================================================
        # FOOD NOT FOUND
        # =================================================

        if not detected_food:

            best_prediction = predictions[0]

            detected_label = best_prediction.get(
                "label",
                "Unknown food"
            )

            confidence = round(
                float(
                    best_prediction.get(
                        "score",
                        0
                    )
                ) * 100,
                1
            )

            readable_label = (
                detected_label
                .replace("_", " ")
                .title()
            )

            print(
                "NO DATABASE MATCH:",
                readable_label
            )

            flash(
                f"AI detected {readable_label}, "
                "but this food is not available "
                "in your nutrition database yet.",
                "error"
            )

            return render_template(
                "scanner.html",
                detected_food=None,
                confidence=confidence,
                detected_label=readable_label
            )

        # =================================================
        # SUCCESS
        # =================================================

        readable_label = (
            detected_label
            .replace("_", " ")
            .title()
        )

        flash(
            f"{detected_food.name} detected successfully! "
            f"AI confidence: {confidence}%",
            "success"
        )

        return render_template(
            "scanner.html",
            detected_food=detected_food,
            confidence=confidence,
            detected_label=readable_label
        )

    # =====================================================
    # AI ERROR
    # =====================================================

    except Exception as e:

        print("")
        print("AI FOOD RECOGNITION ERROR:")
        print(e)
        print("")

        flash(
            "AI could not analyze this image. "
            "Please try another clear food image.",
            "error"
        )

        return redirect(
            url_for("scanner.scanner_page")
        )


# =========================================================
# ADD SCANNED FOOD TO MEAL TRACKER
# =========================================================

@scanner.route(
    "/add-meal",
    methods=["POST"]
)
def add_scanned_meal():

    if "user_id" not in session:

        return redirect(
            url_for("auth.login")
        )

    try:

        food_id = int(
            request.form.get(
                "food_id"
            )
        )

        meal_type = request.form.get(
            "meal_type"
        )

        quantity = float(
            request.form.get(
                "quantity",
                100
            )
        )

        # -------------------------------------------------
        # VALIDATE MEAL TYPE
        # -------------------------------------------------

        if not meal_type:

            flash(
                "Please select a meal type.",
                "error"
            )

            return redirect(
                url_for("scanner.scanner_page")
            )

        # -------------------------------------------------
        # VALIDATE QUANTITY
        # -------------------------------------------------

        if quantity <= 0:

            flash(
                "Quantity must be greater than zero.",
                "error"
            )

            return redirect(
                url_for("scanner.scanner_page")
            )

        # -------------------------------------------------
        # FIND FOOD
        # -------------------------------------------------

        food = Food.query.get(
            food_id
        )

        if not food:

            flash(
                "Selected food was not found.",
                "error"
            )

            return redirect(
                url_for("scanner.scanner_page")
            )

        # -------------------------------------------------
        # CALCULATE NUTRITION
        # -------------------------------------------------

        multiplier = (
            quantity / 100
        )

        calories = (
            food.calories * multiplier
        )

        protein = (
            food.protein * multiplier
        )

        carbs = (
            food.carbs * multiplier
        )

        fat = (
            food.fat * multiplier
        )

        # -------------------------------------------------
        # CREATE MEAL
        # -------------------------------------------------

        meal = Meal(

            user_id=session["user_id"],

            food_id=food.id,

            meal_type=meal_type,

            quantity=quantity,

            calories=calories,

            protein=protein,

            carbs=carbs,

            fat=fat,

            date=date.today()

        )

        db.session.add(
            meal
        )

        db.session.commit()

        # -------------------------------------------------
        # SUCCESS
        # -------------------------------------------------

        flash(
            f"{food.name} added to your "
            f"{meal_type.lower()} successfully!",
            "success"
        )

        return redirect(
            url_for("meals.meal_tracker")
        )

    # -----------------------------------------------------
    # INVALID DATA
    # -----------------------------------------------------

    except (
        ValueError,
        TypeError
    ):

        db.session.rollback()

        flash(
            "Please enter valid meal information.",
            "error"
        )

        return redirect(
            url_for("scanner.scanner_page")
        )

    # -----------------------------------------------------
    # OTHER ERROR
    # -----------------------------------------------------

    except Exception as e:

        db.session.rollback()

        print(
            "Add meal error:",
            e
        )

        flash(
            "Something went wrong while adding the meal.",
            "error"
        )

        return redirect(
            url_for("scanner.scanner_page")
        )