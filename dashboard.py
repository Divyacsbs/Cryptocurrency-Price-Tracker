import streamlit as st
import pandas as pd
import time
import matplotlib.pyplot as plt

st.set_page_config(page_title="Crypto Dashboard", layout="wide")
st.title("Top 10 Cryptocurrency Live Dashboard")
st.caption("Automatically refreshes every minute from crypto_prices.csv")

placeholder = st.empty()

def load_data():
    return pd.read_csv("crypto_prices.csv")

while True:
    df = load_data()

    # Create two columns in the dashboard
    col1, col2 = st.columns([2, 1])
    with col1:
        st.subheader("Latest Top 10 Cryptocurrencies")
        st.dataframe(df, use_container_width=True)

    with col2:
        st.subheader(" Price Bar Chart")
        plt.figure(figsize=(5, 4))
        plt.bar(df["Name"], df["Price"].str.replace('[$,]', '', regex=True).astype(float))
        plt.xticks(rotation=45)
        plt.ylabel("Price (USD)")
        plt.tight_layout()
        st.pyplot(plt)

    time.sleep(60)  # refresh every 1 minutest