import streamlit as st
import pandas as pd
import plotly.express as px

from services.chart_service import get_dashboard_data

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Diabetes Analytics Dashboard")

data = get_dashboard_data()

# ==========================================
# Summary Cards
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Dataset Records",
        data["total_records"]
    )

with col2:
    st.metric(
        "Diabetic",
        data["diabetic_count"]
    )

with col3:
    st.metric(
        "Non-Diabetic",
        data["non_diabetic_count"]
    )

with col4:
    st.metric(
        "Predictions",
        data["total_predictions"]
    )

st.divider()

# ==========================================
# Average Values
# ==========================================

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Average Glucose",
        data["average_glucose"]
    )

with col2:

    st.metric(
        "Average BMI",
        data["average_bmi"]
    )

st.divider()

# ==========================================
# Diabetes Distribution
# ==========================================

pie_df = pd.DataFrame({

    "Outcome": [

        "Diabetic",

        "Non-Diabetic"

    ],

    "Count": [

        data["diabetic_count"],

        data["non_diabetic_count"]

    ]

})

fig = px.pie(

    pie_df,

    names="Outcome",

    values="Count",

    hole=0.4,

    title="Diabetes Distribution"

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# ==========================================
# Age Distribution
# ==========================================

age_df = pd.DataFrame(
    data["age_groups"]
)

fig = px.bar(

    age_df,

    x="label",

    y="value",

    title="Age Group Distribution",

    labels={
        "label": "Age Group",
        "value": "Patients"
    }

)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# BMI Distribution
# ==========================================

bmi_df = pd.DataFrame(
    data["bmi_groups"]
)

fig = px.bar(

    bmi_df,

    x="label",

    y="value",

    title="BMI Distribution",

    labels={
        "label": "BMI Category",
        "value": "Patients"
    }

)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==========================================
# Glucose Distribution
# ==========================================

glucose_df = pd.DataFrame(
    data["glucose_groups"]
)

fig = px.line(

    glucose_df,

    x="label",

    y="value",

    markers=True,

    title="Glucose Distribution",

    labels={
        "label": "Glucose Range",
        "value": "Patients"
    }

)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

# ==========================================
# Prediction Statistics
# ==========================================

col1, col2 = st.columns(2)

with col1:

    st.metric(
        "Predicted Diabetic",
        data["predicted_diabetic"]
    )

with col2:

    st.metric(
        "Predicted Non-Diabetic",
        data["predicted_non_diabetic"]
    )

st.divider()

# ==========================================
# Recent Predictions
# ==========================================

st.subheader("Recent Predictions")

history = []

for patient in data["recent_predictions"]:

    history.append({

        "Name": patient.name,

        "Age": patient.age,

        "Glucose": patient.glucose,

        "BMI": patient.bmi,

        "Prediction": patient.prediction,

        "Probability": patient.probability,

        "Date": patient.created_at

    })

history_df = pd.DataFrame(history)

st.dataframe(
    history_df,
    use_container_width=True
)

# ==========================================
# Download CSV
# ==========================================

if not history_df.empty:

    csv = history_df.to_csv(
        index=False
    )

    st.download_button(

        "📥 Download Prediction History",

        csv,

        file_name="prediction_history.csv",

        mime="text/csv"

    )