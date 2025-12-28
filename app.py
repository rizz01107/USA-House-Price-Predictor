import streamlit as st
import pandas as pd
import pickle
import numpy as np

# 1. Load the trained model
# Ensure 'usa_housing_model.pkl' is in the same folder as this script
model = pickle.load(open('usa_housing_model.pkl', 'rb'))

# Set Page Title and Icon
st.set_page_config(page_title="USA Housing Price Predictor", page_icon="🏠")

st.title("USA House Price Predictor 🏠")
st.markdown("---")
st.write("Enter the housing details below to estimate the market price.")

# 2. Layout with Columns for a cleaner UI
col1, col2 = st.columns(2)

with col1:
    income = st.number_input("Average Area Income ($)", value=60000, step=1000)
    house_age = st.slider("House Age (Years)", 1.0, 15.0, 5.0)
    rooms = st.slider("Number of Rooms", 2.0, 15.0, 6.0)

with col2:
    bedrooms = st.slider("Number of Bedrooms", 1.0, 10.0, 3.0)
    population = st.number_input("Area Population", value=30000, step=500)

# 3. Prediction Logic
if st.button("Predict Price", use_container_width=True):
    # Defining column names exactly as they were during training 
    # This removes the "Inconsistent Feature Names" warning
    cols = ['Avg. Area Income', 'Avg. Area House Age', 'Avg. Area Number of Rooms', 
            'Avg. Area Number of Bedrooms', 'Area Population']
    
    # Create a DataFrame for prediction
    input_df = pd.DataFrame([[income, house_age, rooms, bedrooms, population]], columns=cols)
    
    # Make prediction
    prediction = model.predict(input_df)
    
    # Display the result
    st.markdown("---")
    st.subheader(f"Estimated Market Value: :green[${prediction[0]:,.2f}]")
    st.info("The prediction is based on the Linear Regression model trained on USA housing data.")
    
    
    # http://localhost:8501/#usa-house-price-predictor