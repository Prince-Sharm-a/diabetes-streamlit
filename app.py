import os
import streamlit as st

from models import Base, engine, SessionLocal
from config import Config
from ml_model.train_model import train_model

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# -------------------------------------------------
# Streamlit Page Configuration
# -------------------------------------------------

st.set_page_config(
    page_title="Diabetes Prediction System",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

Base.metadata.create_all(bind=engine)

# -------------------------------------------------
# Train Model (Only First Time)
# -------------------------------------------------

MODEL_PATH = "ml_model/diabetes_model.pkl"
SCALER_PATH = "ml_model/scaler.pkl"

if not os.path.exists(MODEL_PATH) or not os.path.exists(SCALER_PATH):

    with st.spinner("Training Machine Learning Model..."):

        train_model()

    st.success("Model Trained Successfully!")

# -------------------------------------------------
# Sidebar
# -------------------------------------------------

st.sidebar.title("🩺 Diabetes Prediction")

st.sidebar.info(
    """
    ### Navigation

    Select a page from the left sidebar.

    - Prediction
    - Dashboard
    - Dataset
    - Train Model
    - Prediction History
    """
)

# -------------------------------------------------
# Home Page
# -------------------------------------------------

st.title("🩺 Diabetes Prediction System")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Project Information")

    st.write("""
    This project predicts whether a patient is diabetic using:

    - KNN Classification
    - SMOTE
    - StandardScaler
    - SQLAlchemy ORM
    - MySQL Database
    - Streamlit
    """)

with col2:

    st.subheader("Current Status")

    st.success("Database Connected")

    if os.path.exists(MODEL_PATH):

        st.success("Model Loaded")

    else:

        st.error("Model Not Found")

st.markdown("---")

st.info(
    "Choose a page from the sidebar to continue."
)

# streamlit run app.py
