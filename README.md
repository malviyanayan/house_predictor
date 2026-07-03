# 🏠 House Price Prediction

A **full-stack machine learning web application** that predicts house prices based on user input. It pairs a **React.js (Vite)** frontend with a **Flask** REST API backend that serves predictions from a pre-trained **Random Forest** model.

---

## ✨ Features

- Predicts house prices from key features: bedrooms, bathrooms, living area, condition, and nearby schools.
- Modern, responsive UI built with React.js (glassmorphism design, live form validation).
- Lightweight Flask REST API serving real-time predictions from a pre-trained model.
- Fully runnable on localhost — ideal for demos and testing.

---

## 🛠️ Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Frontend** | React.js, Vite, Axios, CSS3 |
| **Backend** | Python, Flask, Flask-CORS |
| **ML / Data** | scikit-learn (Random Forest Regressor), NumPy, Pandas, StandardScaler |
| **Model I/O** | Pickle (serialized model & scaler) |

---

## 📁 Project Structure

### Backend
- **`model/`** — Trained model (`house_price_model.pkl`) and scaler (`scaler.pkl`).
- **`notebook/`** — Jupyter notebook used to train the model, plus the dataset (`house_data.csv`).
- **`app.py`** — Flask application exposing the prediction API.
- **`requirements.txt`** — Python dependencies.

### Frontend
- **`public/`** — Static assets.
- **`src/`** — React source files.
  - **`App.jsx`** — Main component handling the UI and API calls.
  - **`components/`** — Reusable components (`PredictionForm`, `PredictionResult`).
- **`package.json`** — Frontend dependencies and scripts.

---

## 🚀 How to Run the Project

You'll need **two terminals** running at the same time — one for the backend, one for the frontend.

### Step 1: Clone the Repository
```bash
git clone https://github.com/malviyanayan/house_predictor.git
cd house_predictor
```

### Step 2: Set Up the Backend (Flask API — port 5000)
```bash
cd backend

# Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate

# Install dependencies and start the server
pip install -r requirements.txt
python app.py
```
The Flask server runs on `http://127.0.0.1:5000`. **Keep this terminal running.**

### Step 3: Set Up the Frontend (React app — port 5173)
Open a **new terminal**:
```bash
cd frontend
npm install
npm run dev
```
The React app runs on `http://127.0.0.1:5173`. **Keep this terminal running.**

### Step 4: Use the Application
1. Open your browser and go to `http://127.0.0.1:5173`.
2. Enter the house details in the form (bedrooms, bathrooms, living area, etc.).
3. Click **Predict Price**.
4. The predicted price is displayed on screen.

> ⚠️ Both the backend and frontend must be running at the same time. The frontend calls the backend at `http://localhost:5000`, so start the backend first.

---

## 🧠 Model Description

1. **Dataset** — Trained on `house_data.csv`, containing house features and their prices.

2. **Features Used**
   - Number of bedrooms
   - Number of bathrooms
   - Living area (sq ft)
   - Condition of the house (scaled 1–5)
   - Number of schools nearby

3. **Target Variable** — `Price`: the house price to predict.

4. **Data Preprocessing** — Features are normalized with **`StandardScaler`** so that features of different magnitudes don't disproportionately influence the model.

5. **Model** — **Random Forest Regressor**
   - `n_estimators=100` — 100 decision trees.
   - `random_state=42` — reproducible results.
   - **Why Random Forest:** handles non-linear relationships well, resists overfitting when tuned, and provides feature importance — a strong fit for regression tasks.

6. **Evaluation** — Measured using the **R² score** (coefficient of determination) on both training and test sets.

7. **Model Saving** — The trained model (`house_price_model.pkl`) and scaler (`scaler.pkl`) are serialized with `pickle` and stored in `backend/model/`.

---

## 📌 Notes

- If you run into issues, check the terminal logs for both servers.
- To retrain or modify the model, use the Jupyter notebook in `backend/notebook/`.

---

## 🙌 Acknowledgments

Developed as a machine learning full-stack project demonstrating end-to-end model training, API serving, and a modern React frontend.
