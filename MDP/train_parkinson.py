import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib
import os

print("Training Parkinson Disease Model...")

# ---------- FILE PATHS ----------
DATA_FILE = "data/parkinson_cleaned.csv"
MODEL_PATH = "models/parkinson_model.pkl"
SCALER_PATH = "models/parkinson_scaler.pkl"

# Create models folder if not exists
os.makedirs("models", exist_ok=True)

# ---------- LOAD DATA ----------
df = pd.read_csv(DATA_FILE)
print("File loaded. Rows:", len(df))

# ---------- FEATURES & TARGET ----------
# Target column in Parkinson dataset
X = df.drop("status", axis=1)
y = df["status"]

# ---------- TRAIN / TEST SPLIT ----------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# ---------- FEATURE SCALING ----------
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# ---------- MODEL ----------
model = LogisticRegression(max_iter=1000)
model.fit(X_train_scaled, y_train)

# ---------- PREDICTION ----------
y_pred = model.predict(X_test_scaled)

# ---------- EVALUATION ----------
acc = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("\n--- Evaluation ---")
print("Accuracy:", acc)
print("Confusion Matrix:")
print(cm)

# ---------- SAVE MODEL & SCALER ----------
joblib.dump(model, MODEL_PATH)
joblib.dump(scaler, SCALER_PATH)

print("\nModel saved to:", MODEL_PATH)
print("Scaler saved to:", SCALER_PATH)
print("Parkinson model training completed ✅")
