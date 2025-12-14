from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def update_rates():
    db = database.SessionLocal()
    try:
        cars = db.query(models.Car).all()
        
        for car in cars:
            # Determine if luxury based on make/model or high previous price
            is_luxury = car.make in ["Mercedes-Benz", "BMW", "Porsche"] or car.daily_rate > 200
            
            if is_luxury:
                # Luxury cars: ~12,000 - 15,000 INR
                car.daily_rate = 12500.0 if car.make == "Porsche" else 11000.0
            else:
                # Standard cars: ~4,500 - 5,500 INR
                car.daily_rate = 4500.0
        
        db.commit()
        print(f"Successfully updated rates for {len(cars)} cars.")
    except Exception as e:
        print(f"Error updating rates: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_rates()
