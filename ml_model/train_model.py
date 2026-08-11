import joblib
import pandas as pd

from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from imblearn.over_sampling import SMOTE
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from config import Config

def train_model():
    # Connect to MySQL Database
    engine = create_engine(
        Config.SQLALCHEMY_DATABASE_URI
    )

    # Load Dataset from MySQL

    df = pd.read_sql(
        "SELECT * FROM diabetes_data",
        engine
    )

    # Remove database ID because it is NOT an ML feature
    if "id" in df.columns:
        df = df.drop("id", axis=1)

    # Features and target variable
    X = df.drop('Outcome', axis=1)
    y = df["Outcome"]

    # Split Dataset
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Feature Scaling
    scaler = StandardScaler()

    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # Train Model
    smote = SMOTE(random_state=42)

    X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

    # KNN Model Training
    
    model = KNeighborsClassifier(11)

    model.fit(X_train_smote, y_train_smote)

    # Prediction
    y_pred = model.predict(X_test)

    # Evaluation
    accuracy = accuracy_score(y_test, y_pred)

    print("="*50)
    print(f"Model Accuracy: {accuracy*100:.2f}%")
    print("="*50)

    print("\nClassification Report:\n")
    print(classification_report(y_test, y_pred))

    print("\nConfusion Matrix:\n")
    print(confusion_matrix(y_test, y_pred))

    # Save Model
    joblib.dump(model, 'ml_model/diabetes_model.pkl')

    # Save Scaler
    joblib.dump(scaler, 'ml_model/scaler.pkl')

    return {
        "accuracy": accuracy,
        "classification_report": classification_report(
            y_test,
            y_pred,
            output_dict=True
        ),
        "confusion_matrix": confusion_matrix(
            y_test,
            y_pred
        ).tolist()
    }

if __name__ == "__main__":
    train_model()

# run command for this file to train model: python3 -m ml_model.train_model