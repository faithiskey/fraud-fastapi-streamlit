 

import streamlit as st

import requests



# App title

st.title("💳 FINANCIAL FRAUD DETECTION APP")



st.write("Enter transaction details below")



# User Inputs

amt = st.number_input(

    "Transaction Amount",

    min_value=0.0

)



trans_hour = st.number_input(

    "Transaction Hour",

    min_value=0,

    max_value=23,

    step=1

)



distance = st.number_input(

    "Distance",

    min_value=0.0

)



city_pop = st.number_input(

    "City Population",

    min_value=0

)



# Predict Button

if st.button("Predict Fraud"):



    # Data sent to FastAPI

    payload = {

        "amt": amt,

        "trans_hour": trans_hour,

        "distance": distance,

        "city_pop": city_pop

    }



    try:

        # Send request to API

        response = requests.post(

            "http://127.0.0.1:8000/predict",

            json=payload

        )



        result = response.json()



        st.write("### Prediction Result")



        if result["prediction"] == 1:

            st.error("⚠️ Fraud Detected")

        else:

            st.success("✅ Legitimate Transaction")



    except Exception as e:

        st.error(f"API Connection Error: {e}")

