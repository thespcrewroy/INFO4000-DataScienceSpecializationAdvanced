"""This is a Streamlit app that visualizes real-time random data."""
import streamlit as st
import pandas as pd
import numpy as np
import time

"""Create a title for the Streamlit app and provide instructions to the user."""
st.title("📊 Real-Time Random Data")
st.write("Move the slider to change the number of data points.")

"""Create a slider widget in the Streamlit app to select the number of data points to visualize."""
n = st.slider("Number of points", min_value=10, max_value=200, value=50)

"""Generate random data and visualize it in real-time using a line chart in the Streamlit app."""
data = pd.DataFrame(np.random.randn(n, 1), columns=["value"]) # generate random data using numpy and create a pandas DataFrame
chart = st.empty() # create an empty placeholder for the line chart
chart.line_chart(data) # create a line chart using the random data and display it in the Streamlit app

"""Update the line chart in real-time by generating new random data points and appending them to the existing data."""
for i in range(20): # loop to update the line chart in real-time
    new_rows = pd.DataFrame(np.random.randn(n, 1), columns=["value"]) # generate new random data points using numpy and create a pandas DataFrame
    data = pd.concat([data, new_rows], ignore_index=True) # append the new data to the existing data
    chart.line_chart(data) # update the line chart with the new data
    time.sleep(0.1) # pause for a short duration to simulate real-time data updates
