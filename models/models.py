from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from database.extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    age = db.Column(db.Integer)

    gender = db.Column(db.String(20))

    weight = db.Column(db.Float)

    height = db.Column(db.Float)

    goal = db.Column(db.String(50))

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    meals = db.relationship(
        "Meal",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    water_logs = db.relationship(
        "WaterLog",
        backref="user",
        lazy=True,
        cascade="all, delete-orphan"
    )

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(
            self.password_hash,
            password
        )


class Food(db.Model):
    __tablename__ = "foods"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    fdc_id = db.Column(
        db.String(50),
        unique=True
    )

    name = db.Column(
        db.String(150),
        nullable=False
    )

    calories = db.Column(
        db.Float,
        default=0
    )

    protein = db.Column(
        db.Float,
        default=0
    )

    carbs = db.Column(
        db.Float,
        default=0
    )

    fat = db.Column(
        db.Float,
        default=0
    )

    fiber = db.Column(
        db.Float,
        default=0
    )

    meals = db.relationship(
        "Meal",
        backref="food",
        lazy=True
    )


class Meal(db.Model):
    __tablename__ = "meals"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    food_id = db.Column(
        db.Integer,
        db.ForeignKey("foods.id"),
        nullable=False
    )

    meal_type = db.Column(
        db.String(30),
        nullable=False
    )

    quantity = db.Column(
        db.Float,
        default=1
    )

    calories = db.Column(
        db.Float,
        default=0
    )

    protein = db.Column(
        db.Float,
        default=0
    )

    carbs = db.Column(
        db.Float,
        default=0
    )

    fat = db.Column(
        db.Float,
        default=0
    )

    date = db.Column(
        db.Date,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


class WaterLog(db.Model):
    __tablename__ = "water_logs"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    amount_ml = db.Column(
        db.Float,
        nullable=False
    )

    date = db.Column(
        db.Date,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )