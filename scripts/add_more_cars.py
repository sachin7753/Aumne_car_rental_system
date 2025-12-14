from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def add_cars():
    db = database.SessionLocal()
    try:
        new_cars = [
            # Luxury Cars (High Rate)
            models.Car(make="Mercedes-Benz", model="S-Class", year=2024, daily_rate=250.0, available=True),
            models.Car(make="BMW", model="7 Series", year=2024, daily_rate=230.0, available=True),
            models.Car(make="Porsche", model="Panamera", year=2024, daily_rate=280.0, available=True),
            
            # Standard/Premium Cars
            models.Car(make="Tesla", model="Model 3", year=2023, daily_rate=95.0, available=True),
            models.Car(make="Ford", model="Mustang GT", year=2023, daily_rate=110.0, available=True)
        ]
        
        db.add_all(new_cars)
        db.commit()
        print(f"Successfully added {len(new_cars)} new cars to the fleet.")
    except Exception as e:
        print(f"Error adding cars: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_cars()
