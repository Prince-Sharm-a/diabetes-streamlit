import streamlit as st
import pandas as pd

from models.patient import Patient
from models import SessionLocal

session = SessionLocal()

st.set_page_config(
    page_title="Prediction History",
    page_icon="📜",
    layout="wide"
)

st.title("📜 Prediction History")

st.write(
    "View and manage all diabetes predictions."
)

st.divider()

# ==========================================
# Load Data
# ==========================================

patients = (
    session.query(Patient)
    .order_by(Patient.created_at.desc())
    .all()
)

history = []

for patient in patients:

    history.append({

        "ID": patient.id,
        "Name": patient.name,
        "Pregnancies": patient.pregnancies,
        "Glucose": patient.glucose,
        "Blood Pressure": patient.blood_pressure,
        "Skin Thickness": patient.skin_thickness,
        "Insulin": patient.insulin,
        "BMI": patient.bmi,
        "Pedigree": patient.diabetes_pedigree_function,
        "Age": patient.age,
        "Prediction": patient.prediction,
        "Probability": patient.probability,
        "Date": patient.created_at

    })

df = pd.DataFrame(history)

# ==========================================
# Search
# ==========================================

search = st.text_input(
    "Search by Name"
)

if search:

    df = df[
        df["Name"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]

# ==========================================
# Filter
# ==========================================

prediction_filter = st.selectbox(

    "Prediction",

    [

        "All",

        "Diabetic",

        "Non-Diabetic"

    ]

)

if prediction_filter != "All":

    df = df[
        df["Prediction"]
        == prediction_filter
    ]

# ==========================================
# Statistics
# ==========================================

st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(

        "Total Records",

        len(df)

    )

with col2:

    st.metric(

        "Diabetic",

        len(
            df[
                df["Prediction"]
                == "Diabetic"
            ]
        )

    )

with col3:

    st.metric(

        "Non-Diabetic",

        len(
            df[
                df["Prediction"]
                == "Non-Diabetic"
            ]
        )

    )

st.divider()

# ==========================================
# Table
# ==========================================

st.dataframe(

    df,

    use_container_width=True,

    height=500

)

st.divider()

# ==========================================
# Download CSV
# ==========================================

csv = df.to_csv(index=False)

st.download_button(

    "📥 Download CSV",

    csv,

    "prediction_history.csv",

    "text/csv"

)

# ==========================================
# Download Excel
# ==========================================

excel = df.to_excel(
    "prediction_history.xlsx",
    index=False
)

with open(
    "prediction_history.xlsx",
    "rb"
) as file:

    st.download_button(

        "📥 Download Excel",

        file,

        "prediction_history.xlsx"

    )

st.divider()

# ==========================================
# Delete Record
# ==========================================

st.subheader("Delete Prediction")

record_id = st.number_input(

    "Prediction ID",

    min_value=1,

    step=1

)

if st.button(

    "Delete Prediction",

    use_container_width=True

):

    patient = session.query(Patient).get(record_id)

    if patient:

        session.delete(patient)

        session.commit()

        st.success("Prediction Deleted Successfully")

        st.rerun()

    else:

        st.error("Prediction ID Not Found")