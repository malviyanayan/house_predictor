from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import os

app = Flask(__name__)
CORS(app)  # Enable cross-origin requests for React frontend

# Load model and scaler (paths resolved relative to this file so it works from any CWD / OS)
MODEL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'model')
model = pickle.load(open(os.path.join(MODEL_DIR, 'house_price_model.pkl'), 'rb'))
scaler = pickle.load(open(os.path.join(MODEL_DIR, 'scaler.pkl'), 'rb'))

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = np.array([[data['bedrooms'], data['bathrooms'], data['livingArea'], 
                          data['condition'], data['schoolsNearby']]])
    scaled_features = scaler.transform(features)
    prediction = model.predict(scaled_features)[0]
    return jsonify({'predicted_price': prediction*9})

if __name__ == '__main__':
    app.run(debug=True)
