"""A mini data science app using the Iris dataset."""

import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

st.set_page_config("First 30 With Streamlit", page_icon="✨", layout="wide")
st.title("🌸 Mini Data Science App: Iris Classification")