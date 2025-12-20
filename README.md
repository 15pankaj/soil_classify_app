# 🌱 Soil Type Classification and Crop Recommendation System

## 📌 Project Overview

This project is an **end-to-end Machine Learning + Flask web application** that performs **soil type classification** and provides **crop recommendations** based on soil characteristics. The system is designed to help farmers and agricultural planners make **data-driven decisions** for better crop yield and sustainable farming.

The project includes:

* Model training and experimentation in Jupyter Notebook
* A trained ML model
* A Flask-based web interface for real-time predictions

---

## 🎯 Project Objectives

* Classify soil into predefined soil types using ML algorithms
* Recommend suitable crops based on predicted soil type
* Build a complete ML pipeline from training to deployment
* Provide a simple and user-friendly web interface

---

## 🧠 Key Concepts Used

* Supervised Machine Learning (Classification)
* Feature Engineering & Data Preprocessing
* Model Serialization
* Flask Web Framework
* End-to-End ML Deployment
* Smart Agriculture

---

## 📂 Project Structure

```
soil_classify_app/
│
├── app.py                     # Flask application entry point
├── main_code.ipynb            # Model training & experimentation notebook
├── requirements.txt           # Project dependencies
├── .gitignore
│
├── model/
│   └── model.pkl              # Trained ML model
│
├── templates/
│   └── index.html             # Frontend UI (HTML)
│
├── static/
│   └── style.css              # CSS styling
│
└── __pycache__/               # Cache files (ignored)
```

---

## 📊 Dataset & Features

The model uses soil-related parameters such as:

* Nitrogen (N)
* Phosphorus (P)
* Potassium (K)
* pH value
* Additional soil/environmental attributes

**Target Output:**

* Soil Type Classification
* Recommended Crop

---

## ⚙️ Methodology

1. Data collection and cleaning
2. Exploratory Data Analysis (EDA)
3. Feature selection and scaling
4. Training classification models
5. Selecting the best-performing model
6. Saving the trained model
7. Integrating the model with Flask for deployment

---

## 🤖 Machine Learning Models

Multiple models were experimented with in `main_code.ipynb`. The best-performing model was selected based on accuracy and generalization and then saved for deployment.

Libraries used:

* Scikit-learn
* Pandas
* NumPy

---

## 🌐 Web Application (Flask)

* Users input soil parameters via a web form
* Flask backend processes input
* Trained ML model predicts soil type
* Crop recommendation is displayed on the UI

This enables **real-time predictions** without requiring technical knowledge from the user.

---

## ▶️ How to Run the Project Locally

```bash
# Clone the repository
git clone https://github.com/your-username/Soil-Type-Classification-Crop-Recommendation.git

# Navigate to project directory
cd soil_classify_app

# Install dependencies
pip install -r requirements.txt

# Run the Flask application
python app.py
```

Then open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## 📈 Results & Outcome

* Accurate soil type classification
* Meaningful crop recommendations
* Successfully deployed ML model using Flask
* Demonstrates real-world agricultural application

---

