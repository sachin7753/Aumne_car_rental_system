from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

# Car Schemas
class CarBase(BaseModel):
    make: str
    model: str
    year: int
    daily_rate: float = Field(..., gt=0)
    available: bool = True
    image_url: Optional[str] = None
    mileage: Optional[int] = None
    category: str = "Standard"

class CarCreate(CarBase):
    pass

class Car(CarBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

# Rental Schemas
class RentalBase(BaseModel):
    user_name: str
    start_date: datetime
    end_date: datetime

class RentalCreate(RentalBase):
    pass

class Rental(RentalBase):
    id: int
    car_id: int
    rental_date: datetime

    model_config = ConfigDict(from_attributes=True)

# User Schemas
class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# Token Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class DashboardStats(BaseModel):
    total_cars: int
    available_cars: int
    booked_cars: int
