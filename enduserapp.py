import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("car_price_model.pkl")

st.title("Car Price Prediction")

present_price = st.number_input("Present Price")
kms_driven = st.number_input("Kms Driven")
owner = st.number_input("Owner")

if st.button("Predict"):
    
    data = np.array([[present_price, kms_driven, owner]])
    
    prediction = model.predict(data)

    st.success(f"Predicted Price: {prediction[0]}")