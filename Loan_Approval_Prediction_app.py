import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("best_loan_model.pkl")

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦"
)

st.title("🏦 Loan Approval Prediction")
st.write("Enter the applicant and loan details below.")

# Input fields
no_of_dependents = st.number_input(
    "Number of Dependents",
    min_value=0,
    max_value=10,
    value=0
)

education = st.selectbox(
    "Education",
    ["Graduate", "Not Graduate"]
)

self_employed = st.selectbox(
    "Self Employed",
    ["Yes", "No"]
)

income_annum = st.number_input(
    "Annual Income",
    min_value=0,
    value=500000
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0,
    value=1000000
)

loan_term = st.number_input(
    "Loan Term",
    min_value=1,
    value=10
)

cibil_score = st.number_input(
    "CIBIL Score",
    min_value=0,
    max_value=1000,
    value=650
)

residential_assets_value = st.number_input(
    "Residential Assets Value",
    value=0
)

commercial_assets_value = st.number_input(
    "Commercial Assets Value",
    value=0
)

luxury_assets_value = st.number_input(
    "Luxury Assets Value",
    value=0
)

bank_asset_value = st.number_input(
    "Bank Asset Value",
    value=0
)

# Prediction button
if st.button("Predict Loan Approval"):

    input_data = pd.DataFrame({
        "no_of_dependents": [no_of_dependents],
        "education": [education],
        "self_employed": [self_employed],
        "income_annum": [income_annum],
        "loan_amount": [loan_amount],
        "loan_term": [loan_term],
        "cibil_score": [cibil_score],
        "residential_assets_value": [residential_assets_value],
        "commercial_assets_value": [commercial_assets_value],
        "luxury_assets_value": [luxury_assets_value],
        "bank_asset_value": [bank_asset_value]
    })

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.success("Loan Prediction: APPROVED")
    else:
        st.error("Loan Prediction: REJECTED")
