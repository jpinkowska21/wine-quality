import pandas as pd

# Load raw data
data = pd.read_csv("data/raw/winequality.csv", sep=";")
print("Rows before:", len(data))

# Remove duplicated rows
data = data.drop_duplicates()
print("Rows after:", len(data))

# Create the target: 1 = good wine, 0 = other
data["good"] = (data["quality"] >= 6).astype(int)
data = data.drop(columns=["quality"])

# Save processed data
data.to_csv("data/processed/wine.csv", index=False)
