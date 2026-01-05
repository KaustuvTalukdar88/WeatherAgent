import streamlit as st
from weather import get_temperature

st.title("WeatherAgent: Get Current Temperature")

place = st.text_input("Enter a place name:")

if place:
    temp, error = get_temperature(place)
    if error:
        st.error(error)
    else:
        st.success(f"Current temperature in {place}: {temp}°C")
