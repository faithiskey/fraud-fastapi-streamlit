### Financial Fraud Detection App

This project is a machine learning-powered fraud detection application built using Python, FastAPI, Streamlit, and Scikit-learn.

The application predicts whether a financial transaction is fraudulent or legitimate based on transaction-related features such as transaction amount, transaction hour, distance, and city population.

 ## Features
Machine Learning fraud prediction using Scikit-learn
FastAPI backend for serving predictions
Streamlit frontend for interactive user input
REST API integration
Real-time fraud prediction
Deployable on Render and Streamlit Cloud

## Technologies Used
Python
Scikit-learn
FastAPI
Streamlit
NumPy
Pandas
Joblib
Uvicorn

## Input Features

The model uses the following features for prediction:

Transaction Amount
Transaction Hour
Distance
City Population


## How It Works
User enters transaction details in the Streamlit interface
Streamlit sends the data to the FastAPI backend
The trained machine learning model processes the input
The API returns a fraud prediction result
The frontend displays whether the transaction is fraudulent or legitimate

Run Locally

Install Dependencies

pip install -r requirements.txt

Run FastAPI Backend

uvicorn main:app --reload

Run Streamlit Frontend

streamlit run streamlit_main.py

##  Project Structure

Fraud_fastapi_streamlit/
│
├── model/
│   └── fraud_model.pkl
│
├── main.py
├── streamlit_main.py
├── requirements.txt
├── .gitignore
└── README.md

## Deployment

This project can be deployed using:

Render (FastAPI backend)
Streamlit Community Cloud (frontend)
