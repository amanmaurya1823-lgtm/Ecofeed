from datetime import datetime

def user_model(user):
    return {
        "name": user["name"],
        "email": user["email"],
        "password_hash": user["password_hash"],
        "role": user["role"],
        "phone": user.get("phone"),
        "location": user["location"],
        "created_at": datetime.now(datetime.UTC)
    }
