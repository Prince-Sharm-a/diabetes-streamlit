import os
import joblib
import numpy as np

# Get project root directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

# model path
MODEL_PATH = os.path.join(BASE_DIR, 'ml_model', 'diabetes_model.pkl')

SCALER_PATH = os.path.join(BASE_DIR, 'ml_model', 'scaler.pkl')

# Load trained KNN model
# model = joblib.load(MODEL_PATH)
model = None

# Load trained scaler
# scaler = joblib.load(SCALER_PATH)
scaler = None

def load_model():
    global model, scaler
    
    if model is None:
        model = joblib.load(MODEL_PATH)
    
    if scaler is None:
        scaler = joblib.load(SCALER_PATH)

def predict_diabetes(pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, diabetes_pedigree, age):
    # Load model and scaler when prediction is required
    load_model()

    # Same feature order used during model training
    patient_data = np.array([[pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, diabetes_pedigree, age]])

    # Apply same StandardScaler used during training
    patient_data_scaled = scaler.transform(patient_data)

    # KNN prediction
    prediction = model.predict(patient_data_scaled)[0]

    # Prediction probability
    probabilities = model.predict_proba(patient_data_scaled)[0]

    probability = probabilities[int(prediction)] * 100

    # convert prediction into readable text
    if prediction == 1:
        prediction_text = "Diabetic"
    else:
        prediction_text = "Non-Diabetic"

    return {
        "prediction": int(prediction),
        "prediction_text": prediction_text,
        "probability": round(float(probability),2)
    }