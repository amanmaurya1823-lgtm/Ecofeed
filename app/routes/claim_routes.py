from fastapi import APIRouter, HTTPException, Depends
from app.database import food_collection, claims_collection
from app.auth import get_current_user
from datetime import datetime
from bson import ObjectId

router = APIRouter(prefix="/claim")




@router.post("/{food_id}")
def claim_food(
    food_id: str,
    user_id: str = Depends(get_current_user)
):
    food = food_collection.find_one({"_id": ObjectId(food_id)})

    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    if food["status"] != "available":
        raise HTTPException(status_code=400, detail="Food already claimed")

    food_collection.update_one(
        {"_id": ObjectId(food_id)},
        {"$set": {"status": "claimed"}}
    )

    claims_collection.insert_one({
        "food_post_id": ObjectId(food_id),
        "volunteer_id": user_id,
        "claimed_at": datetime.utcnow(),
        "pickup_status": "claimed"
    })

    return {"message": "Food claimed successfully"}

@router.patch("/complete/{food_id}")
def complete_pickup(
    food_id: str,
    user_id: str = Depends(get_current_user)
):
    food = food_collection.find_one({"_id": ObjectId(food_id)})

    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    food_collection.update_one(
    {"_id": ObjectId(food_id)},
    {"$set": {"status": "completed"}}
    )
    claims_collection.update_one(
    {"food_post_id": ObjectId(food_id)},
    {"$set": {"pickup_status": "picked"}}
    )
    food_collection.update_one(
    {"_id": ObjectId(food_id)},
    {"$set": {"status": "completed"}}
    )
    claims_collection.update_one(
    {"food_post_id": ObjectId(food_id)},
    {"$set": {"pickup_status": "picked"}}
    )
    return {"message": "Pickup completed"}


