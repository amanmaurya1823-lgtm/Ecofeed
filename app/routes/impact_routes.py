from fastapi import APIRouter
from app.database import food_collection

router = APIRouter(prefix="/impact", tags=["Impact"])


@router.get("/summary")
def impact_summary():
    # total donated food kg
    pipeline_total_kg = [
        {"$group": {"_id": None, "total": {"$sum": "$quantity_kg"}}}
    ]
    total_result = list(food_collection.aggregate(pipeline_total_kg))

    total_food_saved_kg = total_result[0]["total"] if total_result else 0

    # successful donations = claimed
    successful_donations = food_collection.count_documents({"status": "claimed"})

    # meals estimate (1 meal = 0.5 kg)
    meals_served = int(total_food_saved_kg / 0.5) if total_food_saved_kg else 0

    return {
        "total_food_saved_kg": total_food_saved_kg,
        "successful_donations": successful_donations,
        "meals_served": meals_served
    }
