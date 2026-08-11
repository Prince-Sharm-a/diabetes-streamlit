import os
import streamlit as st
import pandas as pd
import plotly.express as px

from ml_model.train_model import train_model

st.set_page_config(
    page_title="Train Model",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Model Training")

st.write(
    "Retrain the KNN model using the latest records stored in MySQL."
)

st.divider()

MODEL_PATH = "ml_model/diabetes_model.pkl"

if os.path.exists(MODEL_PATH):

    st.success("Model Found")

else:

    st.warning("No trained model available.")

st.divider()

if st.button(
    "🚀 Retrain Model",
    use_container_width=True
):

    with st.spinner("Training KNN Model..."):

        result = train_model()

    st.success("Training Completed Successfully")

    st.divider()

    # ==========================
    # Accuracy
    # ==========================

    st.metric(
        "Accuracy",
        f"{result['accuracy']*100:.2f}%"
    )

    st.divider()

    # ==========================
    # Classification Report
    # ==========================

    st.subheader("Classification Report")

    report = pd.DataFrame(
        result["classification_report"]
    ).transpose()

    st.dataframe(
        report,
        use_container_width=True
    )

    st.divider()

    # ==========================
    # Confusion Matrix
    # ==========================

    st.subheader("Confusion Matrix")

    cm = result["confusion_matrix"]

    cm_df = pd.DataFrame(

        cm,

        index=[
            "Actual 0",
            "Actual 1"
        ],

        columns=[
            "Predicted 0",
            "Predicted 1"
        ]

    )

    fig = px.imshow(

        cm_df,

        text_auto=True,

        title="Confusion Matrix"

    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # ==========================
    # Precision / Recall / F1
    # ==========================

    st.subheader("Model Metrics")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(

            "Precision",

            round(

                report.loc["1", "precision"],

                4

            )

        )

    with col2:

        st.metric(

            "Recall",

            round(

                report.loc["1", "recall"],

                4

            )

        )

    with col3:

        st.metric(

            "F1 Score",

            round(

                report.loc["1", "f1-score"],

                4

            )

        )