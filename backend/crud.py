from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from . import models, schemas
from fastapi import HTTPException

from datetime import datetime

# Cars
def get_cars(db: Session, skip: int = 0, limit: int = 100):
    cars = db.query(models.Car).offset(skip).limit(limit).all()
    now = datetime.now()
    
    # Get IDs of currently rented cars
    active_rentals = db.query(models.Rental.car_id).filter(
        models.Rental.start_date <= now,
        models.Rental.end_date >= now
    ).all()
    rented_car_ids = {r[0] for r in active_rentals}
    
    # Update available status for response (without saving to DB)
    for car in cars:
        if car.id in rented_car_ids:
            car.available = False
            
    return cars

def get_car(db: Session, car_id: int):
    return db.query(models.Car).filter(models.Car.id == car_id).first()

def create_car(db: Session, car: schemas.CarCreate):
    db_car = models.Car(**car.model_dump())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

# Rentals
def create_rental(db: Session, rental: schemas.RentalCreate, car_id: int):
    # Check if car exists
    car = get_car(db, car_id)
    if not car:
        raise HTTPException(status_code=404, detail="Car not found")
    
    if not car.available:
        raise HTTPException(status_code=400, detail="Car is currently not available for rent")

    # Validate dates
    if rental.start_date >= rental.end_date:
        raise HTTPException(status_code=400, detail="Start date must be before end date")

    # Check for overlaps
    # Overlap if (StartA <= EndB) and (EndA >= StartB)
    overlap = db.query(models.Rental).filter(
        models.Rental.car_id == car_id,
        and_(
            models.Rental.start_date <= rental.end_date,
            models.Rental.end_date >= rental.start_date
        )
    ).first()

    if overlap:
        raise HTTPException(status_code=400, detail="Car is not available for the selected dates")

    db_rental = models.Rental(**rental.model_dump(), car_id=car_id)
    db.add(db_rental)
    
    # Mark car as unavailable
    car.available = False
    db.add(car)
    
    db.commit()
    db.refresh(db_rental)
    return db_rental

def delete_rental(db: Session, rental_id: int):
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")
    
    # Get the car and mark it as available
    car = db.query(models.Car).filter(models.Car.id == rental.car_id).first()
    if car:
        car.available = True
        db.add(car)

    db.delete(rental)
    db.commit()
    return {"message": "Rental cancelled successfully"}
