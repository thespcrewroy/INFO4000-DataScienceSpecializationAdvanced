"""This is a simple Streamlit app that demonstrates the use of a slider widget."""

import streamlit as st

"""Create a slider widget in the Streamlit app and display the selected value."""
x = st.slider("Select a value", min_value=0, max_value=100, value=50)
st.write("You selected:", x)