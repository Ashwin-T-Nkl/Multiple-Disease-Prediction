import pandas as pd

print("Cleaning Liver dataset...")

# Load data
df = pd.read_csv("data/liver.csv")

# Rename target column clearly
df = df.rename(columns={"Dataset": "target"})

# Convert Gender to numbers
df["Gender"] = df["Gender"].map({"Male": 0, "Female": 1})

# Fill missing values with column average
df = df.fillna(df.mean(numeric_only=True))

# Save cleaned file
df.to_csv("data/liver_cleaned.csv", index=False)

print("Liver cleaning done")
print("Saved: data/liver_cleaned.csv")
