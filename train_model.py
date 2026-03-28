import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Sample dataset (tum chahe to CSV bhi use kar sakte ho)
data = {
    'Age': [25, 45, 35, 23, 52, 40, 60, 48],
    'Balance': [50000, 60000, 30000, 20000, 80000, 70000, 90000, 65000],
    'Tenure': [2, 5, 3, 1, 7, 6, 8, 5],
    'Exited': [0, 1, 0, 0, 1, 1, 1, 0]
}

df = pd.DataFrame(data)

# Features and Target
X = df[['Age', 'Balance', 'Tenure']]
y = df['Exited']

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "model.pkl")

print("✅ Model trained and saved as model.pkl")