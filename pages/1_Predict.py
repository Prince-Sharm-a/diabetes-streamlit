import streamlit as st

from services.prediction_service import predict_diabetes


st.set_page_config(
    page_title="Prediction",
    page_icon="🩺",
    layout="wide"
)

st.title("🩺 Diabetes Prediction")

st.write("Enter patient details to predict diabetes.")

st.divider()

col1, col2 = st.columns(2)

with col1:

    name = st.text_input(
        "Patient Name"
    )

    pregnancies = st.number_input(
        "Pregnancies",
        min_value=0,
        value=0
    )

    glucose = st.number_input(
        "Glucose",
        min_value=0.0,
        value=120.0
    )

    blood_pressure = st.number_input(
        "Blood Pressure",
        min_value=0.0,
        value=70.0
    )

with col2:

    skin_thickness = st.number_input(
        "Skin Thickness",
        min_value=0.0,
        value=20.0
    )

    insulin = st.number_input(
        "Insulin",
        min_value=0.0,
        value=80.0
    )

    bmi = st.number_input(
        "BMI",
        min_value=0.0,
        value=25.0
    )

    diabetes_pedigree = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.0,
        value=0.5,
        format="%.3f"
    )

age = st.number_input(
    "Age",
    min_value=1,
    value=30
)

st.divider()

if st.button(
    "Predict Diabetes",
    use_container_width=True
):

    result = predict_diabetes(
        pregnancies,
        glucose,
        blood_pressure,
        skin_thickness,
        insulin,
        bmi,
        diabetes_pedigree,
        age
    )

    st.subheader("Prediction Result")

    if result["prediction"] == 1:

        st.error(
            f"Prediction : {result['prediction_text']}"
        )

    else:

        st.success(
            f"Prediction : {result['prediction_text']}"
        )

    st.metric(
        "Confidence",
        f"{result['probability']} %"
    )