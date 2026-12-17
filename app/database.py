from pymongo import MongoClient
import os

MONGO_URL = os.getenv("MONGO_URL")

client = MongoClient(MONGO_URL)
db = client.ecofeed_db

users_collection = db.users
food_collection = db.food_posts
claims_collection = db.claims
impact_collection = db.impact_stats
