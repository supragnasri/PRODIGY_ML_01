import streamlit as st
import pickle
import numpy as np

model = pickle.load(open('house_price_model.pkl', 'rb'))

st.title("House Price Prediction")

area = st.number_input("Square Footage", min_value=100)

bedrooms = st.number_input("Bedrooms", min_value=1)

bathrooms = st.number_input("Bathrooms", min_value=1)

if st.button("Predict Price"):
    prediction = model.predict([[area, bedrooms, bathrooms]])

    st.success(
        f"Estimated House Price: ${prediction[0]:,.2f}"
    )