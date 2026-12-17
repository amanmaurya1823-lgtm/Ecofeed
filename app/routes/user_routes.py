from fastapi import APIRouter, HTTPException
from app.database import users_collection
from app.schemas import UserCreate, LoginSchema
from app.auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/register")
def register_user(user: UserCreate):
    user_data = user.model_dump()

    # email already exists check
    existing = users_collection.find_one({"email": user_data["email"]})
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    # password length limit for bcrypt
    if len(user_data["password"]) > 72:
        raise HTTPException(status_code=400, detail="Password too long (max 72 characters)")

    user_data["password"] = hash_password(user_data["password"])
    users_collection.insert_one(user_data)

    return {"message": "User registered successfully"}


@router.post("/login")
def login_user(data: LoginSchema):
    user = users_collection.find_one({"email": data.email})

    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"user_id": str(user["_id"])})

    return {
        "access_token": token,
        "token_type": "bearer"
    }
