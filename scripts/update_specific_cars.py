from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def update_cars():
    db = database.SessionLocal()
    try:
        # 1. Honda Civic -> Honda City (Price 5000)
        honda = db.query(models.Car).filter(models.Car.make == "Honda", models.Car.model == "Civic").first()
        if honda:
            honda.model = "City"
            honda.daily_rate = 5000.0
            print("Updated Honda Civic to Honda City")

        # 2. Tesla Model 3 -> Maruti Suzuki (Price 5000)
        teslas = db.query(models.Car).filter(models.Car.make == "Tesla", models.Car.model == "Model 3").all()
        for tesla in teslas:
            tesla.make = "Maruti Suzuki"
            tesla.model = "Swift"
            tesla.daily_rate = 5000.0
        print(f"Updated {len(teslas)} Tesla Model 3s to Maruti Suzuki Swift")

        # 3. Ford Mustang -> Innova (Price 5500) (NOT GT)
        mustang = db.query(models.Car).filter(models.Car.make == "Ford", models.Car.model == "Mustang").first()
        if mustang:
            mustang.make = "Toyota"
            mustang.model = "Innova"
            mustang.daily_rate = 5500.0
            print("Updated Ford Mustang to Toyota Innova")

        # 4. Chevrolet Tahoe -> Crysta (Price 5000)
        chevy = db.query(models.Car).filter(models.Car.make == "Chevrolet", models.Car.model == "Tahoe").first()
        if chevy:
            chevy.make = "Toyota"
            chevy.model = "Crysta"
            chevy.daily_rate = 5000.0
            print("Updated Chevrolet Tahoe to Toyota Crysta")

        # 5. Ford Mustang GT -> Price 10000
        gt = db.query(models.Car).filter(models.Car.make == "Ford", models.Car.model == "Mustang GT").first()
        if gt:
            gt.daily_rate = 10000.0
            print("Updated Ford Mustang GT price")

        db.commit()
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    update_cars()
