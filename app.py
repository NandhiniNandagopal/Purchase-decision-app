import streamlit as st
import pandas as pd
import pickle

# Load trained model
with open("purchase_decision_model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Purchase Prediction")

st.title("Purchase Prediction App")

st.write("Enter user details to predict buying behavior")

# Inputs
age = st.number_input("Age", min_value=18, max_value=100, value=25)
salary = st.number_input("Salary", min_value=10000, max_value=200000, value=40000)

# Predict
if st.button("Predict"):
    user_data = pd.DataFrame(
        [[age, salary]],
        columns=["Age", "Salary"]
    )

    prediction = model.predict(user_data)[0]

    if prediction == 1:
        st.success("User will BUY")
    else:
        st.warning("User will NOT buy")
