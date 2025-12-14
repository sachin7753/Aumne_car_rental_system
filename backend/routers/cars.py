from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import crud, models, schemas, database

router = APIRouter(
    prefix="/cars",
    tags=["cars"],
    responses={404: {"description": "Not found"}},
)

@router.post("/", response_model=schemas.Car)
def create_car(car: schemas.CarCreate, db: Session = Depends(database.get_db)):
    return crud.create_car(db=db, car=car)

@router.get("/", response_model=List[schemas.Car])
def read_cars(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    cars = crud.get_cars(db, skip=skip, limit=limit)
    return cars

@router.get("/{car_id}", response_model=schemas.Car)
def read_car(car_id: int, db: Session = Depends(database.get_db)):
    db_car = crud.get_car(db, car_id=car_id)
    if db_car is None:
        raise HTTPException(status_code=404, detail="Car not found")
    return db_car

from .. import auth

@router.post("/{car_id}/rent", response_model=schemas.Rental)
def rent_car(
    car_id: int, 
    rental: schemas.RentalCreate, 
    db: Session = Depends(database.get_db),
    current_user: schemas.UserResponse = Depends(auth.get_current_user)
):
    # Enforce user_name to be the authenticated user's email
    rental.user_name = current_user.email
    return crud.create_rental(db=db, rental=rental, car_id=car_id)
