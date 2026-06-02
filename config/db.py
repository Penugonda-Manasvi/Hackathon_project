from mongoengine import connect
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

connect(
    db="hackathon_platform",
    host=MONGO_URI
)

print("MongoDB connected")