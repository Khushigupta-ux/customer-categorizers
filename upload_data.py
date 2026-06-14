import pandas as pd
from pymongo import MongoClient

# MongoDB Connection URL
client = MongoClient("mongodb+srv://khushigupt0817_db_user:Khushi12345@myfirstcluster.rnsvegv.mongodb.net/?appName=MyFirstCluster")

# Database
db = client["ineuron"]

# Collection
collection = db["customer_segmentation"]

# CSV file read
df = pd.read_csv("clustered_data.csv")

# Convert into dictionary
data = df.to_dict(orient="records")

# Insert into MongoDB
collection.insert_many(data)

print("Data uploaded successfully")