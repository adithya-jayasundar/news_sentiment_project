import streamlit as st
import pandas as pd
import time
import os

def load_predictions():
    # Check if predictions.csv exists
    if os.path.exists('predictions.csv'):
        try:
            df = pd.read_csv('predictions.csv', names=['text', 'prediction'])
        except Exception as e:
            st.error(f"Error reading predictions.csv: {e}")
            df = pd.DataFrame({'text': [], 'prediction': []})
    else:
        st.warning("No predictions available yet. Waiting for data...")
        df = pd.DataFrame({'text': [], 'prediction': []})
    return df

st.title("Real-Time News Sentiment Dashboard")
st.write("This dashboard displays real-time sentiment analysis of news headlines.")

placeholder = st.empty()

while True:
    df = load_predictions()
    with placeholder.container():
        if not df.empty:
            st.dataframe(df)
        else:
            st.write("No data to display.")
    time.sleep(5)
