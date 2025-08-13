
-----

#  College Student Lifestyle Clustering using K-Means & Flask

##  Overview

This project uses **K-Means Clustering** to classify college students into different lifestyle groups based on their daily habits. The model considers **study hours, sleep hours, and extracurricular activities**. The trained model is deployed as a **Flask web application**, allowing users to input their data and find out which lifestyle cluster they belong to.

-----

##  Features

  - **K-Means Clustering** model for unsupervised classification.
  - **Flask backend** to serve the clustering predictions.
  - **`StandardScaler`** for data preprocessing.
  - **Interactive HTML form** for user input.
  - **CSS styling** for a clean and simple interface.

-----

##  Project Structure

```
student_lifestyle_kmeans/
│
├── kmeans_model.py      # Trains and saves the K-Means model and scaler
├── app.py               # Flask application for predictions
├── templates/
│   └── index.html       # Input form and result display
├── static/
│   └── style.css        # CSS styles for the frontend
├── kmeans.csv           # Dataset for training
├── kmeans_model.pkl     # Trained K-Means model
├── scaler.pkl           # Fitted StandardScaler
└── README.md            # Project documentation
```

-----

##  Requirements

To install the necessary dependencies, use `pip`:

```bash
pip install Flask pandas numpy scikit-learn
```

-----

##  Dataset Description

The dataset (`kmeans.csv`) contains three key features representing a student's daily habits. The model automatically groups the data into three clusters (0, 1, 2) which are labeled for a more intuitive user experience.

**Columns:**

  - `study_hours`: Number of hours spent studying per day.
  - `sleep_hours`: Number of hours spent sleeping per day.
  - `activities`: Count of extracurricular activities.

**Cluster Interpretations:**

  - **Cluster 0:** Balanced Lifestyle
  - **Cluster 1:** Highly Active
  - **Cluster 2:** Relaxed Lifestyle

-----

##  How It Works

### Model Training (`kmeans_model.py`)

  - The script loads the `kmeans.csv` dataset.
  - It uses `StandardScaler` to normalize the feature data.
  - A `KMeans` model is trained with `n_clusters=3`.
  - The trained model and the fitted scaler are saved as `kmeans_model.pkl` and `scaler.pkl` respectively, using `joblib`.

### Web Application (`app.py`)

  - The Flask app loads the pre-trained `kmeans_model.pkl` and `scaler.pkl` files.
  - The root route (`/`) displays a web form (`index.html`) where users can input their study hours, sleep hours, and activities count.
  - Upon form submission, the app preprocesses the input using the loaded scaler, predicts the corresponding cluster using the K-Means model, and displays the result with a human-readable lifestyle type.

-----

##  Running the Project

1.  **Train the Model**
    ```bash
    python kmeans_model.py
    ```
2.  **Run the Flask App**
    ```bash
    python app.py
    ```
3.  **Open in Browser**
    Navigate to `http://127.0.0.1:5000/` to use the application.

-----

##  Screenshots
---
Home Page

<img width="511" height="392" alt="Screenshot 2025-08-13 111743" src="https://github.com/user-attachments/assets/b6334b77-e2e9-4a3a-b642-e27b0cc35cfd" />

---

Prediction Result


<img width="470" height="436" alt="Screenshot 2025-08-13 111800" src="https://github.com/user-attachments/assets/0aac0f34-c290-497a-a748-76d7d6c88a6c" />
