import pandas as pd
import joblib

# ---------- LOAD MODELS ----------
liver_model = joblib.load("models/liver_model.pkl")
kidney_model = joblib.load("models/kidney_model.pkl")
parkinson_model = joblib.load("models/parkinson_model.pkl")

# ---------- LOAD SCALERS ----------
liver_scaler = joblib.load("models/liver_scaler.pkl")
kidney_scaler = joblib.load("models/kidney_scaler.pkl")
parkinson_scaler = joblib.load("models/parkinson_scaler.pkl")


# ================= LIVER =================
def predict_liver_disease(input_data):
    df = pd.DataFrame([input_data])

    # Apply scaling
    df_scaled = liver_scaler.transform(df)

    prediction = liver_model.predict(df_scaled)[0]
    probability = liver_model.predict_proba(df_scaled)[0][1]

    return prediction, probability


# ================= KIDNEY =================
def predict_kidney_disease(input_data):
    df = pd.DataFrame([input_data])

    # Apply scaling
    df_scaled = kidney_scaler.transform(df)

    prediction = kidney_model.predict(df_scaled)[0]
    probability = kidney_model.predict_proba(df_scaled)[0][1]

    return prediction, probability


# ================= PARKINSON =================
def predict_parkinson_disease(input_data):
    df = pd.DataFrame([input_data])

    # Apply scaling
    df_scaled = parkinson_scaler.transform(df)

    prediction = parkinson_model.predict(df_scaled)[0]
    probability = parkinson_model.predict_proba(df_scaled)[0][1]

    return prediction, probability
