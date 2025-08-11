from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load saved model and scaler
model = joblib.load("kmeans_model.pkl")
scaler = joblib.load("scaler.pkl")

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    if request.method == "POST":
        try:
            study_hours = float(request.form["study_hours"])
            sleep_hours = float(request.form["sleep_hours"])
            activities = int(request.form["activities"])

            # Prepare data
            user_data = np.array([[study_hours, sleep_hours, activities]])
            user_scaled = scaler.transform(user_data)

            # Predict cluster
            cluster = model.predict(user_scaled)[0]
            lifestyle_type = {
                0: "Balanced Lifestyle",
                1: "Highly Active",
                2: "Relaxed Lifestyle"
            }.get(cluster, "Unknown")

            prediction = f"Cluster: {cluster} → {lifestyle_type}"
        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template("index.html", prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
