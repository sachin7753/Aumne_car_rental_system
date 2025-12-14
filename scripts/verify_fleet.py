
import sys
import os

# Add parent directory to path to allow imports from backend package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.database import SessionLocal
from backend import models

db = SessionLocal()

cars = db.query(models.Car).all()
print(f"Total cars: {len(cars)}")

standard_cars = [c for c in cars if c.category == 'Standard']
luxury_cars = [c for c in cars if c.category == 'Luxury']

print(f"Standard Cars: {len(standard_cars)}")
for car in standard_cars:
    print(f"  - {car.make} {car.model}: Rate={car.daily_rate}, Mileage={car.mileage}")

print(f"Luxury Cars: {len(luxury_cars)}")
for car in luxury_cars:
    print(f"  - {car.make} {car.model}: Rate={car.daily_rate}, Mileage={car.mileage}")
    if car.category != "Luxury":
        print(f"    ERROR: Category mismatch for {car.make} {car.model}")

db.close()
