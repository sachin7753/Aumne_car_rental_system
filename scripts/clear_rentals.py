from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend.database import SQLALCHEMY_DATABASE_URL

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def clear_data():
    db = SessionLocal()
    try:
        # Clear rentals table
        db.execute(text("DELETE FROM rentals"))
        
        # Reset all cars to available
        db.execute(text("UPDATE cars SET available = 1"))
        
        db.commit()
        print("Successfully cleared all bookings and reset car availability.")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    clear_data()
