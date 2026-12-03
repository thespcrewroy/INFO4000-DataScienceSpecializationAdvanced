"""This is a simple Streamlit app to demonstrate the use of columns."""

import streamlit as st

# Create three columns in the Streamlit app and display content in each column
col1, col2, col3 = st.columns(3)

# Display content in each column using the write and text_area methods
col1.write("This is column 1")
col1.text_area("Enter text in column 1", height=150)

# Display content in the second and third columns using the write method
col2.write("This is column 2")
col3.write("This is column 3")