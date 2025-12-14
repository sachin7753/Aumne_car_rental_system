from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def list_cars():
    db = database.SessionLocal()
    try:
        cars = db.query(models.Car).all()
        print(f"{'ID':<5} {'Make':<20} {'Model':<20} {'Price':<10}")
        print("-" * 60)
        for car in cars:
            print(f"{car.id:<5} {car.make:<20} {car.model:<20} {car.daily_rate:<10}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    list_cars()
