import pandas as pd

print("Cleaning Parkinson dataset...")

# Load data
df = pd.read_csv("data/parkinson.csv")

# Remove name column 
if "name" in df.columns:
    df = df.drop(columns=["name"])

# Ensure all values are numeric
df = df.apply(pd.to_numeric, errors="coerce")

# Fill missing values with column average
df = df.fillna(df.mean())

# Save cleaned file
df.to_csv("data/parkinson_cleaned.csv", index=False)

print("Parkinson cleaning done")
print("Saved: data/parkinson_cleaned.csv")
