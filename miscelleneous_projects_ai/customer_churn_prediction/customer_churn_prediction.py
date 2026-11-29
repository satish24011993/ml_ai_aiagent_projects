import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report


# Load the dataset
df = pd.read_csv('customer_churn.csv')

# Display the first few rows of the dataset
print(f"Dataset Sample:\n {df.head()}")

# Basic data preprocessing: handle missing values (if any)
df = df.dropna()

# Convert categorical columns to numerical using one-hot encoding
df_encoded = pd.get_dummies(df, columns=['gender', 'contract_type', 'payment_method'])

# Define features (X) and traget (y)
X = df_encoded.drop('churn', axis=1) # Features
y = df_encoded['churn']  # Target

# Splitting the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X,y, train_size=0.2, random_state=42, stratify=y)

# Feature scaling for numerical stability
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Initialize the Logistic Regression classifier
model = LogisticRegression()

# model fitting
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
class_report = classification_report(y_test, y_pred, zero_division=1)

print(f"Accuracy: {accuracy}")
print(f"Classification Report: {class_report}")

