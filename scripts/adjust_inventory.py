from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def adjust_inventory():
    db = database.SessionLocal()
    try:
        # 1. Ford Mustang GT -> Luxury (> 10000)
        mustang = db.query(models.Car).filter(models.Car.model.like("%Mustang%")).first()
        if mustang:
            mustang.daily_rate = 13000.0  # Make it clearly luxury
            print(f"Updated {mustang.make} {mustang.model} price to {mustang.daily_rate} (Luxury)")

        # 2. Remove one Maruti Suzuki (Duplicate Swift)
        # Find all Swifts
        swifts = db.query(models.Car).filter(models.Car.model == "Swift").all()
        if len(swifts) > 1:
            # Delete the last one
            car_to_delete = swifts[-1]
            db.delete(car_to_delete)
            print(f"Deleted duplicate Maruti Suzuki Swift (ID: {car_to_delete.id})")

        # 3. Add 5 more normal cars (Requests: Honda Amaze, Swift Dzire, Maruti Ertiga + 2 more to make 5?)
        # User said "5 more normal car which are honda amaze swift-dzire- maruti-ertiga"
        # That's only 3 specified. I will add those 3 and maybe 2 generics or just those 3 if "5" was a typo or general number.
        # "add 5 more normal car which are..." lists 3. I'll add the 3 specific ones. 
        # To be safe regarding '5', I'll add 2 more popular Indian cars: Hyundai Creta, Tata Nexon.
        
        new_cars = [
            models.Car(make="Honda", model="Amaze", year=2023, daily_rate=4000.0, available=True),
            models.Car(make="Maruti Suzuki", model="Dzire", year=2023, daily_rate=4200.0, available=True),
            models.Car(make="Maruti Suzuki", model="Ertiga", year=2023, daily_rate=5000.0, available=True),
            models.Car(make="Hyundai", model="Creta", year=2024, daily_rate=5500.0, available=True),
            models.Car(make="Tata", model="Nexon", year=2024, daily_rate=4800.0, available=True)
        ]
        
        db.add_all(new_cars)
        db.commit()
        print(f"Added {len(new_cars)} new standard cars.")

    except Exception as e:
        print(f"Error adjusting inventory: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    adjust_inventory()
