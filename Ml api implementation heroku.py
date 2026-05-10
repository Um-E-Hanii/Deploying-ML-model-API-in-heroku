# -*- coding: utf-8 -*-
"""
Created on Mon May 11 01:47:41 2026

@author: sahal
"""
from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    )

class ModelInput(BaseModel):
    age: int
    sex: int
    bmi: float
    children: int
    smoker: int
    region: int

insurance_model = pickle.load(open("insurance_model.sav", "rb"))

@app.get("/")
def home():
    return {"message": "Insurance API is running"}

@app.post("/insurance_prediction")
def insurance_pred(input_parameters: ModelInput):
    input_list = [
        input_parameters.age,
        input_parameters.sex,
        input_parameters.bmi,
        input_parameters.children,
        input_parameters.smoker,
        input_parameters.region
    ]

    prediction = insurance_model.predict([input_list])

    return {"predicted_insurance_cost": float(prediction[0])}
