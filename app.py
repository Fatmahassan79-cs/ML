import streamlit as st
import pandas as pd
import numpy as np
import joblib
from pathlib import Path

# App Title
st.title("Salary Prediction App")
st.write("Welcome To Our Application")

# Load Best Model
BASE_DIR = Path(__file__).resolve().parent
best_model = joblib.load(BASE_DIR / "models" / "best_model.pkl")

# Load Dataset
df = pd.read_csv(BASE_DIR / "data" / "engineered_salary_data.csv")


# Feature Engineering Functions

def get_age_group(age):
    if age < 30:
        return "20s"
    elif age < 40:
        return "30s"
    elif age < 50:
        return "40s"
    return "50+"


def get_experience_level(years):
    if years < 2:
        return "Entry"
    elif years < 5:
        return "Mid"
    elif years < 10:
        return "Senior"
    return "Expert"


# User Inputs
st.header("Enter Your Information")

age = st.number_input("Enter Age", min_value=18, max_value=100, value=25)

gender = st.selectbox("Select Gender", df["Gender"].dropna().unique())

education = st.selectbox("Select Education Level", df["Education Level"].dropna().unique())

job_title = st.selectbox("Select Job Title", df["Job Title"].dropna().unique())

experience = st.number_input(
    "Years of Experience", min_value=0.0, max_value=60.0, value=2.0
)

# Prediction Button
if st.button("Predict Salary"):

    input_df = pd.DataFrame({
        "Age": [age],
        "Gender": [gender],
        "Education Level": [education],
        "Job Title": [job_title],
        "Years of Experience": [experience],
        "Age_Group": [get_age_group(age)],
        "Experience_Level": [get_experience_level(experience)],
    })

    prediction = best_model.predict(input_df)

    st.success(f"Predicted Salary: {prediction[0]:,.2f}")