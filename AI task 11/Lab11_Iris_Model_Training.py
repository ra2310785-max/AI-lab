# Lab 11: Model Training and Evaluation
# Uses the same processed Iris dataset from Lab 10.

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

df = pd.read_csv("Iris_Processed.csv")

features = ["SepalLengthCm", "SepalWidthCm", "PetalLengthCm", "PetalWidthCm"]
X = df[features]
y = df["Species"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, average="weighted", zero_division=0))
print("Recall:", recall_score(y_test, y_pred, average="weighted", zero_division=0))
print("F1-score:", f1_score(y_test, y_pred, average="weighted", zero_division=0))
print("Confusion matrix:\\n", confusion_matrix(y_test, y_pred))

joblib.dump(model, "Lab11_Iris_Model.joblib")
print("Model saved successfully.")

results = X_test.copy()
results["Actual_Species"] = y_test.values
results["Predicted_Species"] = y_pred
results.to_csv("Lab11_Test_Predictions.csv", index=False)
