from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path=".env")

try:

    mongo_url = os.getenv("MONGODB_URL")

    print("Mongo URL:", mongo_url)

    client = MongoClient(mongo_url)

    client.admin.command("ping")

    print("MongoDB Connected Successfully ✅")

except Exception as e:

    print("Connection Failed ❌")

    print(e)