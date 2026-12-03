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

# Set the title and layout of the Streamlit app
st.set_page_config("First 30 With Streamlit", page_icon="✨", layout="wide")
st.title("🌸 Mini Data Science App: Iris Classification")
st.subheader("A compact end-to-end ML example: load, explore, train, evaluate, predict")

# Load the Iris dataset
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
    species_lookup = dict(enumerate(data.target_names)) # assign numbers from 0 to 2 to data.target_names and convert it to a dictionary
    df['target_name'] = df['target_id'].map(species_lookup) # map the target_id to target_name using the lookup dictionary
    return df, data

# Load the Iris dataset and display it in the Streamlit app
df, data = load_iris_df()
st.subheader("Explore the Iris Dataset")
st.dataframe(df, use_container_width=True) # display the dataframe with a width that fits the container

# Allow the user to select features and parameters for model training
feature_cols = data.feature_names
with st.expander("Feature Selection"):
    sel_features = st.multiselect("Choose Features", options=feature_cols, default=feature_cols[:2])
    test_size = st.slider("Test Size", min_value=0.1, max_value=0.5, value=0.2) # set the test ratio for train-test split
    random_state = st.number_input("Random State", min_value=0, max_value=10000, value=42) # set the seed for random number generation to ensure reproducibility

# Plot a scatter plot of the selected features and color label the points by their target class
if len(sel_features) >= 2: # if the user has selected more than 1 feature
    f1, f2 = sel_features[:2] # separate the first two features for visualization into f1 and f2
    fig, ax = plt.subplots() # create a new figure and axis for the scatter plot
    for label, group in df.groupby("target_name"): # group the dataframe by target_name and iterate over each group
        ax.scatter(group[f1], group[f2], alpha=0.7, label=label) # add each group to the scatter plot with a label and transparency
    ax.set_xlabel(f1)
    ax.set_ylabel(f2)
    ax.legend()
    ax.set_title("Iris Feature Scatter by Class")
    st.pyplot(fig, clear_figure=True) # display the scatter plot in the Streamlit app and clear the figure after displaying it

