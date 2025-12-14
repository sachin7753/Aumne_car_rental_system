from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def add_luxury():
    db = database.SessionLocal()
    try:
        new_cars = [
            models.Car(make="Audi", model="A8 L", year=2024, daily_rate=11500.0, available=True),
            models.Car(make="Jaguar", model="XJ", year=2023, daily_rate=12000.0, available=True),
            models.Car(make="Rolls-Royce", model="Ghost", year=2024, daily_rate=35000.0, available=True),
            models.Car(make="Bentley", model="Flying Spur", year=2024, daily_rate=28000.0, available=True)
        ]
        
        db.add_all(new_cars)
        db.commit()
        print(f"Successfully added {len(new_cars)} luxury cars.")
    except Exception as e:
        print(f"Error adding cars: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_luxury()
