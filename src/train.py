import json
import pickle

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split

SEED = 123

# Load processed data
data = pd.read_csv("data/processed/wine.csv")
X = data.drop(columns=["good"])
y = data["good"]

# Split into training and test sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=SEED, stratify=y
)

# Train the model
model = RandomForestClassifier(n_estimators=200, random_state=SEED)
model.fit(X_train, y_train)

# Evaluate the model
predictions = model.predict(X_test)
metrics = {
    "accuracy": round(accuracy_score(y_test, predictions), 4),
    "f1": round(f1_score(y_test, predictions), 4),
    "rows": len(data),
}
print(metrics)

# Save the model and metrics
with open("models/model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("metrics.json", "w") as f:
    json.dump(metrics, f, indent=4)
