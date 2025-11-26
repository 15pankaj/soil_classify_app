import os
from flask import Flask, render_template, request
import numpy as np
import cv2
from tensorflow.keras.models import load_model

app = Flask(__name__)

# ✅ Load the trained model
model_path = os.path.join("model", "soil_model.keras")
model = load_model(model_path)

# ✅ Labels and Recommendations
labels = ['Alluvial soil', 'Black Soil', 'Clay soil', 'Red soil']
soil_recommendation = {
    "Alluvial soil": "Suitable crops: Wheat, Rice, Jute, Coconut, Sugarcane, Pulses, Oilseed, Groundnut",
    "Black Soil": "Suitable crops: Cotton, Pulses, Soybean, Millets, Linseed, Tobacco, Barley, Sugarcane, Rice",
    "Clay soil": "Suitable crops: Wheat, Rice, Sorghum, Jowar, Groundnut",
    "Red soil": "Suitable crops: Wheat, Cotton, Pulses, Coconut, Tobacco, Millets, Oilseed, Potato, Groundnut, Rice, Orchards"
}

# ✅ Prediction function
def predict_soil(image_path):
    img = cv2.imread(image_path)
    img = cv2.resize(img, (150, 150))
    img = img.astype('float32') / 255.0
    img = np.expand_dims(img, axis=0)

    prediction = model.predict(img)
    confidence = np.max(prediction)
    predicted_index = np.argmax(prediction)

    print(f"[INFO] Prediction raw output: {prediction}")
    print(f"[INFO] Prediction confidence: {confidence}")

    # 🔒 Set a threshold for valid prediction (e.g., 0.7 = 70% confidence)
    if confidence < 0.7:
        return "Unknown or Not a Soil Image", "Please upload a valid soil image."
    
    soil_type = labels[predicted_index]
    return soil_type, soil_recommendation[soil_type]


# ✅ Home Route
@app.route('/')
def index():
    return render_template('index.html')

# ✅ Upload and Predict Route
@app.route('/predict', methods=['POST'])
def upload():
    if 'image' not in request.files:
        return "No file part in request"

    file = request.files['image']
    if file.filename == '':
        return "No selected file"

    if file:
        filepath = os.path.join("static", file.filename)
        file.save(filepath)
        soil_type, recommendation = predict_soil(filepath)
        return render_template('index.html',
                               soil_type=soil_type,
                               recommendation=recommendation,
                               image=file.filename)

if __name__ == '__main__':
    app.run(debug=True)
