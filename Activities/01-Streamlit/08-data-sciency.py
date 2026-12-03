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
st.set_page_config("Iris Dataset Classifier", page_icon="✨", layout="wide")
st.title("🌸 Mini Data Science App: Iris Classification")
st.subheader("A compact end-to-end ML example: load, explore, train, evaluate, predict")

# Load the Iris dataset
@st.cache_data # a decorator used to cache serilizable objects like dataframes where you want a fresh copy of the stored object on every rerun
def load_iris_df():
    """Load the Iris dataset and cache it to avoid reloading on every rerun.

    Returns:
        df (pd.DataFrame): A DataFrame containing the Iris dataset with target names.
        data (Bunch): The original Bunch object returned by load_iris.
    """
    data = cast(Bunch, load_iris(as_frame=True)) # load the iris dataset
    df = data.frame.copy() # create a copy of the data frame to avoid modifying the original data
    df.rename(columns={'target': 'target_id'}, inplace=True) # rename the target column to target_id
    species_lookup = dict(enumerate(data.target_names)) # enumerate data.target_names and convert it to a dictionary
    df['target_name'] = df['target_id'].map(species_lookup) # map the target_id to target_name using the lookup dictionary
    return df, data

# Load the Iris dataset and display it in the Streamlit app
df, data = load_iris_df()
st.subheader("Explore the Iris Dataset")
st.dataframe(df, use_container_width=True) # display the dataframe with a width that fits the container

# Allow the user to select features and parameters for model training
st.subheader("Train the Model")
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
    st.pyplot(fig, clear_figure=True, width=1400) # display the scatter plot in the Streamlit app and clear the figure after displaying it

if sel_features: # if the user has selected at least one feature
    X = df[sel_features].values # extract the selected features columns from the dataframe and convert them to a numpy array
    y = df["target_id"].values # extract the target variable columns from the dataframe and convert it to a numpy array

    # Split the dataset into training and testing sets based on the user's selection in the slider and number input field
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size, # set the test ratio for train-test split based on the user's selection in the slider
        random_state=random_state, # set the seed for based on the user's input in the number input field
        stratify=y # keep the same proportion of each class (species) in both the training and testing sets to ensure that the model is trained on a equally representative sample of the data
    )

    # Train a logistic regression model on the training data and cache the model to avoid retraining on every rerun
    @st.cache_resource # a decorator used to cache unserializable objects like models to avoid retraining on every rerun
    def train_model(X_tr, y_tr):
        """Train a logistic regression model on the training data.

        Args:
            X_tr (np.ndarray): The training features.
            y_tr (np.ndarray): The training target variable.
        Returns:
            model (LogisticRegression): The trained logistic regression model.
        """
        model = LogisticRegression(max_iter=1000) # the default solver supports all three Iris classes
        model.fit(X_tr, y_tr) # train the model to the training data (gradient descent optimization algorithm is used to minimize the loss function)
        return model

    # Train the model and make predictions on the test data
    model = train_model(X_train, y_train)
    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred) # compare the predicted species to the true species in the test set

    # Display the model evaluation metrics in the Streamlit app
    st.space("large")
    st.subheader("Evaluate the Model")
    c1, c2, c3 = st.columns(3)
    c1.metric("Accuracy", f"{acc:.3f}")
    c2.metric("Train size", len(X_train))
    c3.metric("Test size", len(X_test))

    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    fig_cm, ax_cm = plt.subplots() # create a new figure and axis for the confusion matrix
    im = ax_cm.imshow(cm, interpolation="nearest") # display the confusion matrix as an image with nearest neighbor interpolation
    ax_cm.figure.colorbar(im, ax=ax_cm) # add a colorbar to the confusion matrix to indicate the scale of the values
    ax_cm.set_title("Confusion Matrix")
    ax_cm.set_xlabel("Predicted")
    ax_cm.set_ylabel("True")
    ax_cm.set_xticks(range(len(data.target_names)))
    ax_cm.set_yticks(range(len(data.target_names)))
    ax_cm.set_xticklabels(list(data.target_names), rotation=45)
    ax_cm.set_yticklabels(list(data.target_names))
    for (i, j), val in np.ndenumerate(cm): # iterate over the confusion matrix
        ax_cm.text(j, i, str(val), ha="center", va="center") # add the value of each cell in the confusion matrix as text in the center of the cell

    # Display the confusion matrix in the Streamlit app and clear the figure after displaying it
    st.pyplot(fig_cm, clear_figure=True, width=1400)

    # Display the classification report in an expandable section in the Streamlit app
    with st.expander("Classification Report"):
        report = classification_report(
            y_test,
            y_pred,
            target_names=data.target_names,
            output_dict=True,
            zero_division=0,
        )

        accuracy = report.pop("accuracy") # type: ignore
        report_df = pd.DataFrame(report) # convert the classification report dictionary to a DataFrame
        report_df = report_df.T # transpose the DataFrame to have the classes as rows and the metrics as columns

        st.dataframe(
            report_df.style.format({
                "Precision": "{:.2f}",
                "Recall": "{:.2f}",
                "F1-Score": "{:.2f}",
                "Support": "{:.0f}",
            }),
            width=650,
        )

    # Allow the user to input feature values and make predictions with the trained model
    st.subheader("Predict With the Model")
    inputs = []
    cols = st.columns(len(sel_features)) # create a column for each selected feature
    for i, f in enumerate(sel_features): # iterate over the selected features and the values of the features in the training set
        with cols[i]: # for a given feature
            fmin = float(df[f].min()) # get the minimum value of the feature in the training set
            fmax = float(df[f].max()) # get the maximum value of the feature in the training set
            fval = st.slider(f, fmin, fmax, float(np.mean([fmin, fmax]))) # create a slider with the minimum and maximum values of the feature in the training set and the default value as the mean of the minimum and maximum values
            inputs.append(fval) # append the selected value of the feature to the inputs list
    if st.button("Predict Class"): # if the user clicks the "Predict Class" button
        pred_id = int(model.predict([inputs])[0]) # make a prediction with the trained model using the selected feature values
        st.success(f"Predicted: **{data.target_names[pred_id]}**") # display the predicted class in the Streamlit app
else:
    st.warning("Pick at least one feature to train the model.")