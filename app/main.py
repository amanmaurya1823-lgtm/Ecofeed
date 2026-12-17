from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import impact_routes, user_routes, food_routes, claim_routes
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="EcoFeed API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:3000", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(user_routes.router)
app.include_router(food_routes.router)
app.include_router(claim_routes.router)
app.include_router(impact_routes.router)




from fastapi.staticfiles import StaticFiles
from app.database import food_collection

@app.on_event("startup")
def prepare_map():
    food_collection.create_index([("pickup_location", "2dsphere")])

app.mount("/", StaticFiles(directory="app/web", html=True), name="web")
