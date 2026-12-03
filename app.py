import streamlit as st
import requests

# API address
API_URL = "https://titanic-survival-prediction-pi.vercel.app/predict"

# Page configuration
st.set_page_config(
    page_title="Titanic Survival Prediction",
    page_icon="🚢",
    layout="centered"
)

# Application title
st.title("🚢 Titanic Survival Prediction")
st.write(
    "Enter the passenger details below to predict "
    "whether the passenger would have survived."
)

# Passenger information
st.subheader("Passenger Details")

pclass = st.selectbox("Passenger Class", [1, 2, 3])

sex = st.selectbox("Sex", ["male", "female"])

age = st.number_input("Age", min_value=0.0, max_value=100.0, value=25.0)

sibsp = st.number_input(
    "Number of Siblings/Spouses Aboard",
    min_value=0,
    max_value=10,
    value=0
)

parch = st.number_input(
    "Number of Parents/Children Aboard",
    min_value=0,
    max_value=10,
    value=0
)

fare = st.number_input(
    "Ticket Fare",
    min_value=0.0,
    value=7.25
)

cabin = st.text_input("Cabin (Optional)")

embarked = st.selectbox(
    "Port of Embarkation",
    ["S", "C", "Q"]
)

# Prediction button
if st.button("Predict Survival"):

    passenger_data = {
        "Pclass": pclass,
        "Sex": sex,
        "Age": age,
        "SibSp": sibsp,
        "Parch": parch,
        "Fare": fare,
        "Cabin": cabin if cabin else None,
        "Embarked": embarked
    }

    try:
        response = requests.post(API_URL, json=passenger_data)
        response.raise_for_status()

        result = response.json()

        st.subheader("Prediction Result")

        if result["prediction"] == 1:
            st.success("🎉 This passenger is predicted to have survived!")
        else:
            st.error("This passenger is predicted not to have survived.")

    except requests.exceptions.RequestException as error:
        st.error(f"Could not connect to the prediction API: {error}")