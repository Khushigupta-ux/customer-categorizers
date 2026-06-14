from fastapi import FastAPI, Form, Request
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel
from uvicorn import run as app_run
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import os
print("RUNNING FILE:", os.path.abspath(__file__))

from src.pipeline.prediction_pipeline import PredictionPipeline
from src.pipeline.train_pipeline import TrainPipeline
from src.constant.application import *

import warnings
warnings.filterwarnings('ignore')

load_dotenv()

print("MONGODB_URL:",os.getenv("MONGODB_URL"))
print("MONGODB_URL_KEY:",os.getenv("MONGODB_URL_KEY"))
app = FastAPI()


templates = Jinja2Templates(directory='templates')
print(type(templates))
print(templates)


origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")
class CustomerData(BaseModel):
        Age : int
        Education  : int
        Marital_Status  : int
        Parental_Status : int
        Children  : int
        Income  : int
        Total_Spending  : int
        Days_as_Customer  : int
        Recency  : int
        Wines  : int
        Fruits  : int
        Meat : int
        Fish   : int
        Sweets : int
        Gold  : int
        Web  : int
        Catalog  : int
        Store  : int
        Discount_Purchases  : int
        Total_Promo  : int
        NumWebVisitsMonth  : int
        

@app.get("/train")
async def trainRouteClient():
    try:
        train_pipeline = TrainPipeline()

        train_pipeline.run_pipeline()

        return Response("Training successful !!")

    except Exception as e:
        return Response(f"Error Occurred! {e}")

@app.get("/test_env")
async def test_env():
     mongo_url=os.getenv("MONGODB_URL")
     return {"MONGODB_URL": mongo_url}

     
@app.get("/")
async def predictGetRouteClient(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="customer.html",
        context={"context": ""}
    )
    
@app.post("/")
async def predictRouteClient(
    request: Request,
    Age: int = Form(...),
    Education: int = Form(...),
    Marital_Status: int = Form(...),
    Parental_Status: int = Form(...),
    Children: int = Form(...),
    Income: int = Form(...),
    Total_Spending: int = Form(...),
    Days_as_Customer: int = Form(...),
    Recency: int = Form(...),
    Wines: int = Form(...),
    Fruits: int = Form(...),
    Meat: int = Form(...),
    Fish: int = Form(...),
    Sweets: int = Form(...),
    Gold: int = Form(...),
    Web: int = Form(...),
    Catalog: int = Form(...),
    Store: int = Form(...),
    Discount_Purchases: int = Form(...),
    Total_Promo: int = Form(...),
    NumWebVisitsMonth: int = Form(...)
):
    try:

        input_data = [
            Age,
            Education,
            Marital_Status,
            Parental_Status,
            Children,
            Income,
            Total_Spending,
            Days_as_Customer,
            Recency,
            Wines,
            Fruits,
            Meat,
            Fish,
            Sweets,
            Gold,
            Web,
            Catalog,
            Store,
            Discount_Purchases,
            Total_Promo,
            NumWebVisitsMonth
        ]

        print("Received Data:", input_data)

        prediction_pipeline = PredictionPipeline()

        predicted_cluster = prediction_pipeline.run_pipeline(
            input_data=input_data
        )
        print("PREDICTION =", predicted_cluster)
        print("TYPE =", type(predicted_cluster))

        return templates.TemplateResponse(
            request=request,
            name="customer.html",
            context={
                "context": str(int(predicted_cluster[0]))
            }
        )

    except Exception as e:
        print("ERROR:", str(e))

        return JSONResponse(
            content={
                "status": False,
                "error": str(e)
            },
            status_code=500
        )


if __name__ == "__main__":
    import uvicorn
    print("MONGODB_URL:",os.getenv("MONGODB_URL"))
    print("MONGODB_URL_KEY:",os.getenv("MONGODB_URL_KEY"))
    uvicorn.run(app,host="127.0.0.1",port=APP_PORT)
    
    
