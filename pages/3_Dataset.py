import streamlit as st
import pandas as pd

from sqlalchemy import text

from models import SessionLocal

session = SessionLocal()

st.set_page_config(
    page_title="Dataset",
    page_icon="📁",
    layout="wide"
)

st.title("📁 Diabetes Dataset")

st.write(
    "Manage the diabetes training dataset stored in MySQL."
)

st.divider()

# =====================================
# Search
# =====================================

search = st.text_input(
    "Search by Glucose, Age or Outcome"
)

query = """
SELECT *
FROM diabetes_data
"""

if search:

    query += f"""
    WHERE
        Glucose LIKE '%{search}%'
        OR Age LIKE '%{search}%'
        OR Outcome LIKE '%{search}%'
    """

df = pd.read_sql(
    text(query),
    session.bind
)

st.dataframe(
    df,
    use_container_width=True,
    height=450
)

st.divider()

# =====================================
# Add New Record
# =====================================

st.subheader("Add New Training Record")

col1, col2 = st.columns(2)

with col1:

    pregnancies = st.number_input(
        "Pregnancies",
        min_value=0
    )

    glucose = st.number_input(
        "Glucose",
        min_value=0
    )

    blood_pressure = st.number_input(
        "Blood Pressure",
        min_value=0
    )

    skin_thickness = st.number_input(
        "Skin Thickness",
        min_value=0
    )

with col2:

    insulin = st.number_input(
        "Insulin",
        min_value=0
    )

    bmi = st.number_input(
        "BMI",
        min_value=0.0
    )

    pedigree = st.number_input(
        "Diabetes Pedigree Function",
        min_value=0.0,
        format="%.3f"
    )

    age = st.number_input(
        "Age",
        min_value=1
    )

outcome = st.selectbox(

    "Outcome",

    [0,1],

    format_func=lambda x:
    "Non-Diabetic" if x==0 else "Diabetic"

)

if st.button(
    "Add Record",
    use_container_width=True
):

    session.execute(

        text("""

        INSERT INTO diabetes_data(

            Pregnancies,
            Glucose,
            BloodPressure,
            SkinThickness,
            Insulin,
            BMI,
            DiabetesPedigreeFunction,
            Age,
            Outcome

        )

        VALUES(

            :p,
            :g,
            :bp,
            :st,
            :i,
            :bmi,
            :dpf,
            :age,
            :o

        )

        """),

        {

            "p": pregnancies,
            "g": glucose,
            "bp": blood_pressure,
            "st": skin_thickness,
            "i": insulin,
            "bmi": bmi,
            "dpf": pedigree,
            "age": age,
            "o": outcome

        }

    )

    session.commit()

    st.success("Record Added Successfully")

    st.rerun()

st.divider()

# =====================================
# Delete Record
# =====================================

st.subheader("Delete Record")

record_id = st.number_input(

    "Record ID",

    min_value=1,

    step=1

)

if st.button(

    "Delete Record",

    use_container_width=True

):

    session.execute(

        text("""

        DELETE FROM diabetes_data

        WHERE id=:id

        """),

        {

            "id": record_id

        }

    )

    session.commit()

    st.success("Record Deleted Successfully")

    st.rerun()