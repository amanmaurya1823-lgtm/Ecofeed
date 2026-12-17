from fastapi import APIRouter,HTTPException,Depends,Query
from typing import List
from app.auth import get_current_user
from datetime import datetime
from app.database import food_collection
from app.schemas import FoodCreate

router = APIRouter(prefix="/food")

@router.post("/donate")
def donate_food(
    food: FoodCreate,
    user_id: str = Depends(get_current_user)
):


    if food.expiry_time <= datetime.utcnow():
        raise HTTPException(status_code=400, detail="Food expiry time must be in the future")

    food_data = food.model_dump()
    food_data["status"] = "available"
    food_data["created_at"] = datetime.utcnow()

    food_collection.insert_one(food_data)

    return {"message": "Food donation posted successfully"}

@router.get("/nearby")
def find_nearby_food(
    lat: float = Query(...),
    lon: float = Query(...),
    radius_km: float = 5
):
    foods = food_collection.find({
        "status": "available",
        "pickup_location": {
            "$near": {
                "$geometry": {
                    "type": "Point",
                    "coordinates": [lon, lat]
                },
                "$maxDistance": radius_km * 1000
            }
        }
    })

    result = []
    for food in foods:
        food["_id"] = str(food["_id"])
        result.append(food)

    return result
