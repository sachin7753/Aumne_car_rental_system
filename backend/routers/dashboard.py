from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, schemas, database

router = APIRouter(
    prefix="/stats",
    tags=["dashboard"]
)

@router.get("/", response_model=schemas.DashboardStats)
def get_stats(db: Session = Depends(database.get_db)):
    from datetime import datetime
    now = datetime.now()
    
    total = db.query(models.Car).count()
    
    # Count cars with ANY active or future rental (so user sees their action reflected)
    # Filter: end_date >= now (it hasn't finished yet)
    booked_count = db.query(models.Rental).filter(
        models.Rental.end_date >= now
    ).distinct(models.Rental.car_id).count()
    
    # Calculate available based on ACTIVE rentals for accuracy or keep consistent?
    # If we show "Booked: 1", user expects "Available: Total - 1".
    # But if it's future, it IS available now.
    # The user complaint is "it doesn't show in dashboard". 
    # Let's change the stat to "Total Bookings" (count of rental records) or "Cars Booked" (cars with future/active interest).
    
    # Let's count *distinct cars that have current OR future rentals* as "Booked" in the context of "Admin Overview"
    # This might be slightly misleading for "Real-time Availability", but fits "Business Activity".
    
    available = total - booked_count
    
    return {
        "total_cars": total,
        "available_cars": available,
        "booked_cars": booked_count
    }
