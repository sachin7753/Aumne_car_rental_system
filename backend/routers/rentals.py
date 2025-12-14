from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, database

router = APIRouter(
    prefix="/rentals",
    tags=["rentals"],
    responses={404: {"description": "Not found"}},
)

from typing import List
from .. import auth, models, schemas

@router.get("/my", response_model=List[schemas.Rental])
def get_my_rentals(
    db: Session = Depends(database.get_db),
    current_user: schemas.UserResponse = Depends(auth.get_current_user)
):
    return db.query(models.Rental).filter(models.Rental.user_name == current_user.email).all()

@router.delete("/{rental_id}")
def cancel_rental(
    rental_id: int, 
    db: Session = Depends(database.get_db),
    current_user: schemas.UserResponse = Depends(auth.get_current_user)
):
    # Verify ownership
    rental = db.query(models.Rental).filter(models.Rental.id == rental_id).first()
    if not rental:
        raise HTTPException(status_code=404, detail="Rental not found")
        
    if rental.user_name != current_user.email:
        raise HTTPException(status_code=403, detail="Not authorized to cancel this rental")
        
    return crud.delete_rental(db=db, rental_id=rental_id)
