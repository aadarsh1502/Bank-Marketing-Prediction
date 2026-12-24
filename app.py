import streamlit as st
import numpy as np
import pandas as pd
import pickle

st.set_page_config(page_title="Bank Subscription Predictor", layout="wide")

# CSS 
page_bg = """
<style>
body {
    background: linear-gradient(135deg, #FFE8D6, #FFF1E6);
}
.big-title {
    text-align: center;
    font-size: 36px;
    color: #1A5276;
    font-weight: 700;
}
.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    margin-bottom: 20px;
}
div.stButton > button {
    background-color: #1A5276;
    color: white;
    padding: 12px 20px;
    font-size: 18px;
    border-radius: 10px;
    border: none;
    width: 100%;
}
</style>
"""
st.markdown(page_bg, unsafe_allow_html=True)

# TITLE
st.markdown("<div class='big-title'>💼 Bank Subscription Prediction App</div>", unsafe_allow_html=True)

# LOAD FILES
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))
model_cols = pickle.load(open("columns.pkl", "rb"))

# INPUT FORM
st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("👤 Personal & Financial Information")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age", 18, 100)
    job = st.selectbox("Job", [
        "admin.", "blue-collar", "entrepreneur", "housemaid",
        "management", "retired", "self-employed", "services",
        "student", "technician", "unemployed", "unknown"
    ])
    marital = st.selectbox("Marital Status", ["married", "single", "divorced"])

with col2:
    education = st.selectbox("Education", ["primary", "secondary", "tertiary", "unknown"])
    balance = st.number_input("Balance (€)", -20000, 200000)
    housing = st.selectbox("Housing Loan", ["yes", "no"])

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div class='card'>", unsafe_allow_html=True)
st.subheader("💳 Loan & Campaign Information")

col3, col4 = st.columns(2)

with col3:
    loan = st.selectbox("Personal Loan", ["yes", "no"])
    duration = st.number_input("Call Duration (seconds)", 0, 5000)

with col4:
    campaign = st.number_input("Campaign Contacts", 1, 50)
    pdays = st.number_input("Days Passed Since Last Contact (999=never)", -1, 999)

col5, col6 = st.columns(2)

with col5:
    previous = st.number_input("Previous Contacts", 0, 50)

with col6:
    poutcome = st.selectbox("Previous Outcome", ["success", "failure", "other", "unknown"])

st.markdown("</div>", unsafe_allow_html=True)

# PREPROCESS FUNCTION
def preprocess_input():
    df = pd.DataFrame({
        "age": [age],
        "job": [job],
        "marital": [marital],
        "education": [education],
        "balance": [balance],
        "housing": [housing],
        "loan": [loan],
        "duration": [duration],
        "campaign": [campaign],
        "pdays": [pdays],
        "previous": [previous],
        "poutcome": [poutcome]
    })

    df = pd.get_dummies(df)

    # Add missing columns
    for col in model_cols:
        if col not in df:
            df[col] = 0

    df = df[model_cols]

    df = scaler.transform(df)

    return df

# PREDICT 
if st.button("🔮 Predict Subscription"):
    final_input = preprocess_input()
    pred = model.predict(final_input)[0]

    if pred == 1:
        st.success("✔ The customer WILL subscribe to the term deposit!")
    else:
        st.error("✘ The customer will NOT subscribe.")

st.caption("Created by Aadarsh • ML Web App")
