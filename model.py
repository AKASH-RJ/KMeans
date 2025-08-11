import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import joblib

# Load dataset
df = pd.read_csv("kmeans.csv")

# Features
X = df[['study_hours', 'sleep_hours', 'activities']]

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train KMeans model
model = KMeans(n_clusters=3, random_state=42)
model.fit(X_scaled)

# Save model and scaler
joblib.dump(model, "kmeans_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("✅ Model and scaler saved successfully!")
