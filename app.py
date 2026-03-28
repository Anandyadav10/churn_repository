import streamlit as st
import joblib
import numpy as np

# Load model
model = joblib.load("model.pkl")

st.title("Customer Churn Prediction App")

st.write("Enter customer details:")

# Inputs
age = st.number_input("Enter Age", min_value=18, max_value=100, value=30)
balance = st.number_input("Enter Balance", min_value=0)
tenure = st.number_input("Enter Tenure (years)", min_value=0, max_value=10)

# Prediction
if st.button("Predict"):
    input_data = np.array([[age, balance, tenure]])
    
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Customer will churn")
    else:
        st.success("✅ Customer will not churn")