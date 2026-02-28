import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Generate synthetic dataset based on Pima Indians Diabetes clinical distributions
np.random.seed(42)
data_size = 1000

# Feature distributions (approximate clinical ranges)
glucose = np.random.randint(60, 200, data_size)
bmi = np.random.uniform(18, 45, data_size)
age = np.random.randint(21, 81, data_size)
blood_pressure = np.random.randint(40, 120, data_size)

# Risk scoring logic (simplified clinical rules for 4 features)
risk_score = (
    (glucose > 130).astype(int) * 3 +
    (bmi > 28).astype(int) * 2 +
    (age > 45).astype(int) +
    (blood_pressure > 90).astype(int)
)

# Convert to binary outcome (Diabetes: 1, Healthy: 0)
diabetes_outcome = (risk_score >= 3).astype(int)

df = pd.DataFrame({
    "Glucose": glucose,
    "BMI": bmi,
    "Age": age,
    "BloodPressure": blood_pressure,
    "Outcome": diabetes_outcome
})

X = df.drop("Outcome", axis=1)
y = df["Outcome"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train Decision Tree
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

# Evaluation
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

# Save model
joblib.dump(model, "diabetes_model.pkl")

print(f"Diabetes Model (4 features) trained! Accuracy: {acc:.2f}")
print("\nClassification Report:")
print(report)