# https://www.kaggle.com/datasets/gzdekzlkaya/credit-card-fraud-detection-dataset
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix, classification_report

# Load the dataset
dataset = pd.read_csv('creditcard_fraud_detection.csv')

print(f'dataset:')
print(dataset.head())

X = dataset.drop('Class', axis=1)
y = dataset['Class']

X_train, X_test, y_train, y_test = train_test_split(X,y,random_state=42, test_size=0.2, stratify=y)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = RandomForestClassifier(n_estimators=100, random_state=42)

# Train the model
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# model evaluation
accuracy = accuracy_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)
cr = classification_report(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print(f"Accuracy Score: {accuracy_score}")
print(f"F1 Score: {f1}")
print(f"Classification Report: {cr}")
print(f"Confusion Matrix: {cm}")

