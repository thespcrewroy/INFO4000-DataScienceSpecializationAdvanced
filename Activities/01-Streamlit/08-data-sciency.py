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

st.set_page_config("First 30 With Streamlit", page_icon="✨", layout="wide")
st.title("🌸 Mini Data Science App: Iris Classification")
st.subheader("A compact end-to-end ML example: load, explore, train, evaluate, predict")

@st.cache_data # a decorator used to cache the data of data loading functions
def load_iris_df():
    data = cast(Bunch, load_iris(as_frame=True)) # from sklearn.datasets import load_iris
    df = data.frame.copy()
    