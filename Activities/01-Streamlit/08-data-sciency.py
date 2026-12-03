"""A mini data science app using the Iris dataset."""

import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
from typing import cast

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
from sklearn.utils import Bunch

"""Set the title and layout of the Streamlit app"""
st.set_page_config("First 30 With Streamlit", page_icon="✨", layout="wide")
st.title("🌸 Mini Data Science App: Iris Classification")
st.subheader("A compact end-to-end ML example: load, explore, train, evaluate, predict")

@st.cache_data # a decorator used to cache the data of data loading functions
def load_iris_df():
    """Load the Iris dataset and cache it to avoid reloading on every rerun.

    Returns:
        df (pd.DataFrame): A DataFrame containing the Iris dataset with target names.
        data (Bunch): The original Bunch object returned by load_iris.
    """
    data = cast(Bunch, load_iris(as_frame=True)) # load the iris dataset
    df = data.frame.copy() # create a copy of the data frame to avoid modifying the original data
    df.rename(columns={'target': 'target_id'}, inplace=True) # rename the target column to target_id
    df['target_name'] = df['target_id'].map(dict(enumerate(data.target_names))) # map the target_id to target_name
    return df, data

"""Load the Iris dataset and display it in the Streamlit app"""
df, data = load_iris_df()
st.subheader("Explore the Iris Dataset")
st.dataframe(df, use_container_width=True)



