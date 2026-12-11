"""
This is a Streamlit UI test app for INFO 4000. It allows users to input their name, 
select the number of random points to generate, and optionally upload an image. Upon 
clicking the "Run" button, the app generates a line chart of random values and displays 
any uploaded image in the output area. The results remain visible.
"""
import numpy as np
import pandas as pd
import streamlit as st

# Set Page Configuration
st.set_page_config("Random Points UI", page_icon="📊", layout="wide")

# Streamlit UI Title and Caption
st.title("Streamlit UI Test App")
st.caption(":material/person: Built by **Swapnil Roy**")

# Create Two Columns for Inputs and Outputs
left_col, right_col = st.columns([1, 2], gap="large")

# Left Column: Inputs
with left_col:
    # Input Container
    st.header("Inputs")

    # Instructions Expander
    with st.expander("Instructions", expanded=True):
        st.write(
            "Type your name, choose the number of random points, and optionally upload an image. "
            "Click *Run* to generate the chart and preview any uploaded image in the *Outputs* area."
        )

    # Input Fields
    name = st.text_input("Name")
    n_points = st.number_input("Points", min_value=1, max_value=100, value=32, step=1)
    uploaded_image = st.file_uploader("Optional Image Upload", type=["png", "jpg", "jpeg", "gif"])
    run_clicked = st.button("Run", type="primary", width="stretch")

# Right Column: Outputs
with right_col:
    # Output Container
    st.header("Outputs")
    results = st.container(border=True)

    # Display Results in Tabs
    with results:
        summary_tab, details_tab = st.tabs(["Summary", "Details"])

        # Generate Chart and Display Results on Run
        if run_clicked: # if the Run button is clicked
            st.session_state["completed_run"] = {
                "name": name.strip(), # store the name in session state
                "image": uploaded_image.getvalue() if uploaded_image is not None else None, # store the image in session state
                "image_name": uploaded_image.name if uploaded_image is not None else None, # store the image name in session state
                "data": pd.DataFrame({
                    "x": np.arange(1, int(n_points) + 1), # generate x values from 1 to n_points
                    "random_value": np.random.randn(int(n_points)), # generate random values from a normal distribution
                }), # store the generated data in session state
            } # store the results in session state

        if "completed_run" in st.session_state: # if there is a completed run in session state
            completed_run = st.session_state["completed_run"] # retrieve the completed run from session state
            chart_data = completed_run["data"] # retrieve the generated data from the completed run

            # Display Results in Summary Tab
            with summary_tab:
                if completed_run["name"]:
                    st.success(f"How's it going {completed_run['name']}!")
                else:
                    st.info("Run complete. Add a name and click Run for a personalized greeting.")

                st.line_chart(chart_data, x="x", y="random_value")

                if completed_run["image"] is not None:
                    st.image(completed_run["image"], caption="Uploaded Image Preview", width="stretch")

            # Display Details in the Details Tab
            with details_tab:
                st.subheader("Generated Data")
                st.dataframe(chart_data, width="stretch")

                st.subheader("Run Details")
                st.write(f"Points generated: {len(chart_data)}")
                st.write(f"Mean value: {chart_data['random_value'].mean():.3f}")
                if len(chart_data) >= 2:
                    st.write(f"Standard deviation: {chart_data['random_value'].std():.3f}")
                else:
                    st.write("Standard deviation: N/A — requires at least two points.")

                if completed_run["image_name"] is not None:
                    st.write(f"Uploaded file: {completed_run['image_name']}")
                else:
                    st.write("Uploaded file: none")

        # Show Instructions if No Run Has Been Completed Yet
        else:
            with summary_tab:
                st.info("Use the inputs on the left before clicking *Run*.")

            with details_tab:
                st.write("Details will appear here after the app runs.")
