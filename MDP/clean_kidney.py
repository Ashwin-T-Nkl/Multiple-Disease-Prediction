import pandas as pd

print("Cleaning Kidney dataset...")

# Load data
df = pd.read_csv("data/kidney.csv")

# Remove ID column 
if "id" in df.columns:
    df = df.drop(columns=["id"])

# Replace text junk with NaN
df = df.replace(["?", "\t", " "], pd.NA)

# Convert yes/no to 1/0
binary_cols = [
    "rbc", "pc", "pcc", "ba", "htn", "dm",
    "cad", "appet", "pe", "ane"
]

for col in binary_cols:
    if col in df.columns:
        df[col] = df[col].map({
            "yes": 1, "no": 0,
            "present": 1, "notpresent": 0,
            "abnormal": 1, "normal": 0,
            "poor": 1, "good": 0
        })

# Convert target column
df["classification"] = df["classification"].map({
    "ckd": 1,
    "notckd": 0
})

# Convert everything to numbers
df = df.apply(pd.to_numeric, errors="coerce")

# Fill missing values with column average
df = df.fillna(df.mean())

# Save cleaned file
df.to_csv("data/kidney_cleaned.csv", index=False)

print("Kidney cleaning done")
print("Saved: data/kidney_cleaned.csv")
