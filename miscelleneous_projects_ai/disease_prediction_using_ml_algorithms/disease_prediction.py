# https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings('ignore')

# Step 1: Load Dataset
df = pd.read_csv('heart_disease.csv')

# Display first few rows
print("Dataset Sample:")
print(df.head())

# Step 2: Data Preprocessing
# Handle missing values (if any)
print("\nMissing Values:\n", df.isnull().sum())

# Feature Scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(df.drop('target', axis=1))
X = pd.DataFrame(X_scaled, columns=df.columns[:-1])
y = df['target']

# Step 3: Split the Dataset
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42,stratify=y)


# Step 4: Train Multiple ML Models

# 1. Logistic Regression
log_model = LogisticRegression()
log_model.fit(X_train, y_train)

# Predictions
y_pred = log_model.predict(X_test)

# Model Evaluation
log_accuracy = accuracy_score(y_test, y_pred)
log_cm = confusion_matrix(y_test, y_pred)
log_classif_report = classification_report(y_test, y_pred)
print(f"Logistic Regression Accuracy: {log_accuracy:.2f}")

# 2. Random Forest Classifier
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)
rf_pred = rf_model.predict(X_test)
rf_accuracy = accuracy_score(y_test, rf_pred)
print(f"Random Forest Accuracy: {rf_accuracy:.2f}")

# Step 5: Evaluate the Best Model
best_model = rf_model if rf_accuracy > log_accuracy else log_model
best_preds = rf_pred if rf_accuracy > log_accuracy else y_pred

print("\n Best Model Metrics:")
print("Accuracy Score:", accuracy_score(y_test, best_preds))
print("Classification Report:\n", classification_report(y_test, best_preds))
print("Confusion Matrix:\n", confusion_matrix(y_test, best_preds))

# Visualize the best Confusion Matrix
plt.figure(figsize=(10,5))
sns.heatmap(confusion_matrix(y_test, best_preds), annot=True, cmap='Blues', fmt='d')
plt.title("Confusion Matrix")
plt.xlabel('Predicted Values')
plt.ylabel('Actual Values')
plt.show()


# Step 7: Make Prediction on New Data
new_data = pd.DataFrame({
    'age':[45],
    'sex':[1],
    'cp':[2],
    'trestbps': [130],
    'chol': [230],
    'fbs': [0],
    'restecg': [1],
    'thalach':[150],
    'exang': [0],
    'oldpeak': [0.5],
    'slope': [2],
    'ca': [0],
    'thal': [2]
})

# Scale new data
new_data_scaled = scaler.transform(new_data)
prediction = best_model.predict(new_data_scaled)
print("\nPrediction for New Data:", "At Risk of Heart Disease" if prediction[0] == 1 else "No Heart Disease")