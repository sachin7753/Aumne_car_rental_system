from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import sys
import os

# Add backend to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from backend import models, database

def clear_users():
    db = database.SessionLocal()
    try:
        # Delete all users
        num_users = db.query(models.User).delete()
        db.commit()
        print(f"Successfully deleted {num_users} user accounts.")
    except Exception as e:
        print(f"Error deleting users: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    clear_users()
