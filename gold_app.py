import streamlit as st
import joblib
import numpy as np

# 1. Load the trained model
# This expects 'gold_price_model.pkl' to be in the same folder
model = joblib.load('gold_price_model.pkl')

# 2. App Title and Description
st.title("Gold Price Prediction App")
st.write("""
### Enter Financial Indicators
This app predicts the daily closing price of **Gold** based on the S&P 500 index, Oil prices, Silver prices, and the EUR/USD exchange rate.
""")

# 3. User Input Fields
# We use columns to make the layout look professional
col1, col2 = st.columns(2)

with col1:
    sp500 = st.number_input('S&P 500 Index', value=2800.0, step=10.0)
    silver = st.number_input('Silver Price (USD)', value=20.0, step=0.5)

with col2:
    oil = st.number_input('Oil Price (USD)', value=60.0, step=1.0)
    eur_usd = st.number_input('EUR/USD Exchange Rate', value=1.2, step=0.01)

# 4. Prediction Logic
if st.button('Predict Gold Price'):
    # Prepare input data in the exact order the model expects:
    # [sp500 close, oil close, silver close, eur_usd]
    input_data = np.array([[sp500, oil, silver, eur_usd]])
    
    # Make prediction
    prediction = model.predict(input_data)
    
    # Display Result
    st.success(f"Predicted Gold Price: ${prediction[0]:.2f}")