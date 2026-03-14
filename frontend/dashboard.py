import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import pandas as pd

from backend.game_engine import generate_market
from backend.bias_detector import detect_anchoring, detect_herding
from backend.scoring_engine import calculate_score
from backend.analytics_engine import generate_bias_chart


st.set_page_config(page_title="Bias Detection Arena", layout="wide")

st.title("Behavioral Bias Detection Arena")

st.write("Welcome to the financial bias detection simulator.")


# Generate market scenario
market = generate_market()

st.subheader("Market Scenario")

st.write("Market Price:", market["price"])
st.write("Market News:", market["news"])
st.write("Market Sentiment:", market["sentiment"])
st.write("Majority Traders Decision:", market["majority_choice"])


# Player input
st.subheader("Your Decision")

estimate = st.number_input("Estimate the fair value", value=100)

player_choice = st.selectbox(
    "Your Action",
    ["buy", "sell"]
)


reference_price = 100


# Decision button
if st.button("Submit Decision"):

    anchoring = detect_anchoring(estimate, reference_price)

    herding = detect_herding(player_choice, market["majority_choice"])

    confirmation = False


    bias_results = {
        "anchoring": int(anchoring),
        "herding": int(herding),
        "confirmation": int(confirmation)
    }


    score = calculate_score([anchoring, herding, confirmation])


    st.subheader("Result")

    st.success(f"Your Score: {score}")


    if anchoring:
        st.warning("Anchoring Bias Detected")

    if herding:
        st.warning("Herding Behavior Detected")

    if confirmation:
        st.warning("Confirmation Bias Detected")


    st.subheader("Bias Analytics")

    fig = generate_bias_chart(bias_results)

    st.pyplot(fig)


# Player history
st.subheader("Player History")

try:

    data = pd.read_csv("data/player_history.csv")

    st.dataframe(data)

except:

    st.info("No player history data available yet.")