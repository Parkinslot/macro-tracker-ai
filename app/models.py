from datetime import datetime

from sqlalchemy import Column, Integer, String, Float, DateTime
from app.database import Base


class Meal(Base):
    __tablename__ = "meals"

    id = Column(Integer, primary_key=True, index=True)

    meal_type = Column(String, default="comida")
    description = Column(String, default="sin detalle")

    calories = Column(Float, default=0)
    protein = Column(Float, default=0)
    carbs = Column(Float, default=0)
    fats = Column(Float, default=0)

    magnesium_mg = Column(Float, default=0)
    zinc_mg = Column(Float, default=0)
    vitamin_d_iu = Column(Float, default=0)
    omega3_g = Column(Float, default=0)
    vitamin_c_mg = Column(Float, default=0)
    potassium_mg = Column(Float, default=0)
    selenium_mcg = Column(Float, default=0)

    b1_mg = Column(Float, default=0)
    b2_mg = Column(Float, default=0)
    b3_mg = Column(Float, default=0)
    b6_mg = Column(Float, default=0)
    b12_mcg = Column(Float, default=0)

    created_at = Column(DateTime, default=datetime.now)


class MacroGoal(Base):
    __tablename__ = "macro_goals"

    id = Column(Integer, primary_key=True, index=True)

    calories = Column(Float, default=2200)
    protein = Column(Float, default=160)
    carbs = Column(Float, default=250)
    fats = Column(Float, default=70)