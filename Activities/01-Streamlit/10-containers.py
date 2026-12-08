"""This demo shows how to use containers to reserve space for future content. The content is only populated after a button click."""
import streamlit as st
import numpy as np
import pandas as pd

# Set page configuration
st.set_page_config("Containers Demo", page_icon="🧩", layout="wide")
st.title("Containers")

# Create two columns
left, right = st.columns([1, 1])
with left:
    st.header("Inputs")
    n = st.slider("Rows", min_value=10, max_value=300, value=100)
    go = st.button("Primary Action")
with right:
    st.header("Outputs")
    results = st.container() # reserve a block for results
    notes = st.container() # separate block for messages or notes

# Populate containers later (after click)
if go:
    with results:
        st.subheader("Random Chart")
        st.line_chart(np.random.randn(n, 3)) # display a line chart with n rows and 3 columns of random data
        st.subheader("Corresponding DataFrame")
        st.dataframe(pd.DataFrame(np.random.randn(5, 3), columns=list("ABC"))) # display a dataframe with 5 rows and 3 columns of random data
    with notes:
        st.info("Tip: You can add more elements to this container on future runs.")
