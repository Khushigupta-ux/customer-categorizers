import os
import sys
import pandas as pd
import certifi
import pymongo
from dotenv import load_dotenv
load_dotenv()
from src.constant.database import DATABASE_NAME
from src.constant.env_variable import MONGODB_URL_KEY
from src.exception import CustomerException

ca = certifi.where()


class MongoDBClient:
    client = None

    def __init__(self, database_name="ineuron",collection_name="customer_segmentation"):
        try:
            if MongoDBClient.client is None:
                mongo_db_url = os.getenv("MONGODB_URL")

                if mongo_db_url is None:
                    raise Exception(
                        f"Environment key: {MONGODB_URL_KEY} is not set."
                    )

            

            self.client = pymongo.MongoClient(
                mongo_db_url,
                tlsCAFile=ca
            )
            self.database = self.client[database_name]
            self.collection = self.database[collection_name]

            print("MONGO CONNECTED SUCCESSFULLY")

            self.collection.delete_many({})
            print("Deleted existing data from the collection")

            df=pd.read_csv(r"notebooks\marketing_campaign.csv",delimiter="\t")
            df.columns=df.columns.str.strip()

            df=df.astype(str)
            data=df.to_dict(orient="records")
            self.collection.insert_many(data)
            print(f"Successfully uploaded {len(data)} records to MongoDB")

            """ Fetch and print a few records from MongoDb for verification"""
            sample_data=list(self.collection.find({},{"_id":0}).limit(5))
            print("\nSample Data from MongoDB:")
            for record in sample_data:
                print(record)


        except Exception as e:
            raise CustomerException(e, sys)


if __name__ == "__main__":
    mongodb_client = MongoDBClient()