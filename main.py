

from fastapi import FastAPI

from pydantic import BaseModel

import joblib

import numpy as np



# Load trained model

model = joblib.load("model/fraud_model.pkl")



# Create FastAPI app

app = FastAPI()



# Input schema

class FraudInput(BaseModel):

    amt: float

    trans_hour: int

    distance: float

    city_pop: int



# Home route

@app.get("/")

def home():

    return {"message": "Fraud Detection API Running"}



# Prediction route

@app.post("/predict")

def predict(data: FraudInput):



    # Convert input into numpy array

    input_data = np.array([[

        data.amt,

        data.trans_hour,

        data.distance,

        data.city_pop

    ]])



    # Make prediction

    prediction = model.predict(input_data)[0]



    return {

        "prediction": int(prediction)

    }