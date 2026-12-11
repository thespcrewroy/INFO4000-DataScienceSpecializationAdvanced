"""A simple Streamlit app to demonstrate a basic UI layout."""
import streamlit as st
import numpy as np

# Set page configuration
st.set_page_config(page_title="Mini UI Demo", layout="wide")
st.title("My Mini UI Interface")
st.caption("A tidy interface to test the boundaries of Streamlit.")
st.sidebar.header("⚙️ Options")
show_image = st.sidebar.checkbox("Show sample image", value=True)
column_layout = st.sidebar.selectbox("Column layout", ["Balanced", "Wider Image", "Wider Chart"])
data_points = st.sidebar.slider("Chart data points", min_value=10, max_value=200, value=50, step=10)
series_count = st.sidebar.slider("Chart series", min_value=1, max_value=5, value=3)

# Main section
st.header("Main Section")
if show_image:
    column_ratios = {"Balanced": [1, 1], "Wider Image": [2, 1], "Wider Chart": [1, 2]}
    image_container, chart_container = st.columns(column_ratios[column_layout]) # resolves column layout based on user selection
    with image_container: # on the image container
        st.image("https://picsum.photos/800", caption="Sample Image", use_container_width=True) # display a sample image
else: # if the user selects to hide the image
    chart_container = st.container() # just show the chart container

# Display the chart in the chart container
with chart_container:
    st.subheader("Welcome!")
    st.write("Generate a sample chart and adjust it with the sidebar options.")
    if st.button("Generate Chart"):
        st.session_state["demo_chart_data"] = np.random.randn(data_points, series_count) # generate random data for the chart and store it in session state
    if "demo_chart_data" in st.session_state:
        st.line_chart(st.session_state["demo_chart_data"])
