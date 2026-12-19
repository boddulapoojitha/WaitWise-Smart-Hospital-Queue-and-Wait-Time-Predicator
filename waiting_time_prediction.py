
import os
import joblib
import numpy as np
import pandas as pd

from datetime import datetime
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

from settings import (
    MODEL_PATH,
    DEPARTMENTS,
    DEFAULT_CONSULTATION_TIME,
    MAX_WAITING_TIME
)

from db_connection import (
    get_patient_by_id,
    get_queue
)


# ==========================================
# MACHINE LEARNING DATASET
# ==========================================

def create_sample_dataset():

    np.random.seed(42)

    total_records = 1000

    data = pd.DataFrame({
        "queue_ahead": np.random.randint(0, 30, total_records),
        "consultation_time": np.random.randint(5, 25, total_records),
        "doctors_available": np.random.randint(1, 4, total_records),
        "hour": np.random.randint(8, 21, total_records),
        "department": np.random.randint(0, len(DEPARTMENTS), total_records)
    })

    # Generate sample waiting times
    data["waiting_time"] = (
        (data["queue_ahead"] * data["consultation_time"])
        / data["doctors_available"]
    )

    # Add a small peak-hour effect
    data["waiting_time"] += np.where(
        (data["hour"] >= 10) & (data["hour"] <= 13),
        8,
        0
    )

    # Add random variation
    data["waiting_time"] += np.random.normal(
        0,
        5,
        total_records
    )

    data["waiting_time"] = (
        data["waiting_time"].clip(
            lower=0,
            upper=MAX_WAITING_TIME
        )
    )

    return data


# ==========================================
# TRAIN MACHINE LEARNING MODEL
# ==========================================

def train_model():

    data = create_sample_dataset()

    features = [
        "queue_ahead",
        "consultation_time",
        "doctors_available",
        "hour",
        "department"
    ]

    X = data[features]
    y = data["waiting_time"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    # Save model
    joblib.dump(model, MODEL_PATH)

    print("Model trained successfully!")
    print(f"Mean Absolute Error: {mae:.2f} minutes")

    return model


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

def load_model():

    if os.path.exists(MODEL_PATH):

        try:
            return joblib.load(MODEL_PATH)
        except Exception:
            print("Saved model could not be loaded. Retraining.")

    return train_model()


# ==========================================
# DEPARTMENT ENCODING
# ==========================================

def get_department_code(department):

    if department in DEPARTMENTS:
        return DEPARTMENTS.index(department)

    return 0


# ==========================================
# PREDICT WAITING TIME
# ==========================================

def predict_waiting_time(patient_id):

    patient = get_patient_by_id(patient_id)

    if not patient:
        return 0

    if patient["status"] != "Waiting":
        return 0

    department = patient["department"]

    queue = get_queue(department)

    # Find patients waiting before this patient
    queue_ahead = 0

    for queued_patient in queue:

        if queued_patient["id"] == patient_id:
            break

        if queued_patient["status"] in [
            "Waiting",
            "In Consultation"
        ]:
            queue_ahead += 1

    # Current hour
    current_hour = datetime.now().hour

    # Default consultation time
    consultation_time = DEFAULT_CONSULTATION_TIME

    # Demo assumption: one doctor available
    doctors_available = 1

    department_code = get_department_code(
        department
    )

    input_data = pd.DataFrame([{
        "queue_ahead": queue_ahead,
        "consultation_time": consultation_time,
        "doctors_available": doctors_available,
        "hour": current_hour,
        "department": department_code
    }])

    model = load_model()

    prediction = model.predict(input_data)[0]

    prediction = max(
        0,
        min(MAX_WAITING_TIME, prediction)
    )

    return round(float(prediction))


# ==========================================
# PREDICT WAITING TIME FROM INPUT
# ==========================================

def predict_custom_waiting_time(
    queue_ahead,
    consultation_time,
    doctors_available,
    hour,
    department
):

    model = load_model()

    input_data = pd.DataFrame([{
        "queue_ahead": queue_ahead,
        "consultation_time": consultation_time,
        "doctors_available": doctors_available,
        "hour": hour,
        "department": get_department_code(department)
    }])

    prediction = model.predict(input_data)[0]

    return round(
        max(0, min(MAX_WAITING_TIME, float(prediction)))
    )


# ==========================================
# MODEL INFORMATION
# ==========================================

def get_model_information():

    return {
        "Model": "Random Forest Regressor",
        "Algorithm": "Supervised Machine Learning",
        "Training Records": 1000,
        "Features": 5,
        "Departments": len(DEPARTMENTS),
        "Model File": str(MODEL_PATH)
    }


# ==========================================
# MAIN TEST
# ==========================================

if __name__ == "__main__":

    model = load_model()

    print("\nWaitWise ML Model")
    print("---------------------------")

    print("Model loaded successfully!")

    print(
        predict_custom_waiting_time(
            queue_ahead=5,
            consultation_time=10,
            doctors_available=1,
            hour=11,
            department="General Medicine"
        ),
        "minutes"
    )
