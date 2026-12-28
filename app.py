import streamlit as st

from pages.dataset import dataset_show
from pages.database import database_show
from pages.visualization import visualization_show
from pages.prediction import prediction_show

# Configure the Streamlit application
st.set_page_config(
    page_title="Final Project: ML Pipeline Deployment",
    layout="wide"
)

# Hide list of python files on the top of the side bar
st.markdown("""
    <style>
        [data-testid="stSidebarNav"] {display: none;}
    </style>
""", unsafe_allow_html=True)

# Display the main application title
st.title("Final Project: ML Pipeline Deployment")

# Create a title for the navigation sidebar
st.sidebar.title("Deployment Steps")

# Create a radio button menu for navigating between pages
page = st.sidebar.radio(
    "Select Step",
    [
        "Step 1. Dataset",
        "Step 2. Database",
        "Step 3. Visualization",
        "Step 4. Prediction",
    ]
)

# Display the selected page
if page == "Step 1. Dataset":
    dataset_show()

elif page == "Step 2. Database":
    database_show()

elif page == "Step 3. Visualization":
    visualization_show()

elif page == "Step 4. Prediction":
    prediction_show()