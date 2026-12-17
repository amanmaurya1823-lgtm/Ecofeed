from pydantic import BaseModel
from typing import List
from datetime import datetime



class Location(BaseModel):
    type: str
    coordinates: List[float]

class UserCreate(BaseModel):
    name: str
    email: str
    password: str
    role: str
    location: Location

class FoodCreate(BaseModel):
    food_name: str
    quantity_kg: float
    expiry_time: datetime
    pickup_location: Location

class LoginSchema(BaseModel):
    email: str
    password: str

