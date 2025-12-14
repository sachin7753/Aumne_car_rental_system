from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import sys
import os
from datetime import datetime

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def debug_stats():
    db = database.SessionLocal()
    try:
        now = datetime.now()
        print(f"Server Time (now): {now}")
        
        rentals = db.query(models.Rental).all()
        print(f"\nTotal Rentals in DB: {len(rentals)}")
        
        for r in rentals:
            status = "ACTIVE" if r.start_date <= now <= r.end_date else "INACTIVE"
            print(f"Rental ID {r.id}: Car {r.car_id} | Start: {r.start_date} | End: {r.end_date} | Status: {status}")
            
        # Re-run dashboard logic
        booked_count = db.query(models.Rental).filter(
            models.Rental.start_date <= now,
            models.Rental.end_date >= now
        ).distinct(models.Rental.car_id).count()
        
        print(f"\nDashboard 'Booked' Count Logic Result: {booked_count}")
        
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    debug_stats()
