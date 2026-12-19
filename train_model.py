
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from waiting_time_prediction import create_sample_dataset
from settings import MODEL_PATH


# ==========================================
# TRAINING FUNCTION
# ==========================================

def train_and_save_model():

    print("\n================================")
    print("       WAITWISE MODEL TRAINING")
    print("================================\n")

    # Generate sample dataset
    print("Generating sample patient dataset...")

    data = create_sample_dataset()

    print("Dataset generated successfully!")
    print("Total records:", len(data))

    # ======================================
    # SELECT FEATURES
    # ======================================

    features = [
        "queue_ahead",
        "consultation_time",
        "doctors_available",
        "hour",
        "department"
    ]

    target = "waiting_time"

    X = data[features]

    y = data[target]

    print("\nFeatures selected:")
    print(features)

    # ======================================
    # SPLIT DATASET
    # ======================================

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42
    )

    print("\nTraining records:", len(X_train))
    print("Testing records:", len(X_test))

    # ======================================
    # CREATE RANDOM FOREST MODEL
    # ======================================

    print("\nTraining Random Forest Regressor...")

    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        min_samples_split=2,
        min_samples_leaf=1,
        random_state=42,
        n_jobs=-1
    )

    # Train model
    model.fit(X_train, y_train)

    print("Model training completed!")

    # ======================================
    # MODEL PREDICTION
    # ======================================

    predictions = model.predict(X_test)

    # ======================================
    # MODEL EVALUATION
    # ======================================

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    mse = mean_squared_error(
        y_test,
        predictions
    )

    rmse = mse ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    print("\n================================")
    print("       MODEL EVALUATION")
    print("================================")

    print(f"Mean Absolute Error : {mae:.2f} minutes")
    print(f"Mean Squared Error  : {mse:.2f}")
    print(f"Root Mean Squared Error : {rmse:.2f}")
    print(f"R2 Score : {r2:.4f}")

    # ======================================
    # SAVE TRAINED MODEL
    # ======================================

    joblib.dump(model, MODEL_PATH)

    print("\n================================")
    print("MODEL SAVED SUCCESSFULLY!")
    print("================================")

    print("Saved location:", MODEL_PATH)

    return model


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    train_and_save_model()
