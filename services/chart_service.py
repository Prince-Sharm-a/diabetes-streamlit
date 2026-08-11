from sqlalchemy import text

from models import SessionLocal
from models.patient import Patient

session = SessionLocal()

def get_dashboard_data():
    # Basic Dataset Statistics

    total_records = session.execute(
        text("SELECT COUNT(*) FROM diabetes_data")
    ).scalar()

    diabetic_count = session.execute(
        text("SELECT COUNT(*) FROM diabetes_data WHERE Outcome = 1")
    ).scalar()

    non_diabetic_count = session.execute(
        text("SELECT COUNT(*) FROM diabetes_data WHERE Outcome = 0")
    ).scalar()

    # Average Glucose 
    
    average_glucose = session.execute(
        text("SELECT AVG(Glucose) FROM diabetes_data")
    ).scalar()

    # Average BMI

    average_bmi = session.execute(
        text("SELECT AVG(BMI) FROM diabetes_data")
    ).scalar()

    # Age Group Distribution

    age_groups = session.execute(
        text("""
            SELECT
                CASE
                    WHEN Age < 30 THEN 'Below 30'
                    WHEN Age BETWEEN 30 AND 39 THEN '30-39'
                    WHEN Age BETWEEN 40 AND 49 THEN '40-49'
                    WHEN Age BETWEEN 50 AND 59 THEN '50-59'
                    ELSE '60+'
                END AS age_group,
                COUNT(*) AS count
            FROM diabetes_data
            GROUP BY age_group
            ORDER BY Min(Age)
        """)
    ).mappings().all()

    # BMI Group Distribution
    bmi_groups = session.execute(
        text("""
            SELECT
                CASE
                    WHEN BMI < 18.5 THEN 'Underweight'
                    WHEN BMI < 25 THEN 'Normal weight'
                    WHEN BMI < 30 THEN 'Overweight'
                    ELSE 'Obese'
                END AS bmi_group,
                COUNT(*) AS count
            FROM diabetes_data
            GROUP BY bmi_group
            ORDER BY 
                CASE
                    WHEN bmi_group = 'Underweight' THEN 1
                    WHEN bmi_group = 'Normal weight' THEN 2
                    WHEN bmi_group = 'Overweight' THEN 3
                    WHEN bmi_group = 'Obese' THEN 4
                END
        """)
    ).mappings().all()

    # Glucose Distribution

    glucose_groups = session.execute(
        text("""
            SELECT
                CASE
                    WHEN Glucose < 80 THEN 'Below 80'
                    WHEN Glucose BETWEEN 80 AND 99 THEN '80-99'
                    WHEN Glucose BETWEEN 100 AND 125 THEN '100-125'
                    WHEN Glucose BETWEEN 126 AND 160 THEN '126-160'
                    ELSE 'Above 160'
                END AS glucose_group,
                COUNT(*) AS count
            FROM diabetes_data
            GROUP BY glucose_group
            ORDER BY (MIN(Glucose))
        """)
    ).mappings().all()

    # Website Prediction Statistics

    total_predictions = session.query(Patient).count()

    predicted_diabetic = session.query(Patient).filter(
        Patient.prediction=='Diabetic'
    ).count()

    predicted_non_diabetic = session.query(Patient).filter(
        Patient.prediction=='Non-Diabetic'
    ).count()

    # Recent Predictions 
    recent_predictions = (
        session.query(Patient).order_by(Patient.created_at.desc()).limit(10).all()
    )

    # Return Dashboard Data
    return {
        "total_records": total_records,
        "diabetic_count": diabetic_count,
        "non_diabetic_count": non_diabetic_count,
        "average_glucose": round(float(average_glucose or 0), 2),
        "average_bmi": round(float(average_bmi or 0), 2),
        "age_groups": [
            {
                "label": row['age_group'],
                "value": row['count']
            }
            for row in age_groups
        ],
        "bmi_groups": [
            {
                "label": row['bmi_group'],
                "value": row['count']
            }
            for row in bmi_groups
        ],
        "glucose_groups": [
            {
                "label": row['glucose_group'],
                "value": row['count']
            }
            for row in glucose_groups
        ],
        "total_predictions": total_predictions,
        "predicted_diabetic": predicted_diabetic,
        "predicted_non_diabetic": predicted_non_diabetic,
        "recent_predictions": recent_predictions
    }