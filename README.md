# 🏠 Smart Home Automation System (SmartAdapt AI)

A Machine Learning-based Smart Home Automation system that predicts room occupancy using a Random Forest Classifier and automatically controls AC, Fan, and Lights through an interactive Streamlit dashboard.

---

## 🚀 Project Overview

This project uses environmental parameters such as:

- Hour
- Minute
- Temperature
- Light Level
- Motion Detection

to predict whether a room is occupied or not.

Based on the prediction, the system automatically controls:

- ❄️ AC
- 🌪 Fan
- 💡 Lights

---

## 🧠 How It Works

1. The user inputs current room conditions.
2. The trained Random Forest model predicts occupancy.
3. The system calculates prediction confidence (probability).
4. Automation logic decides which devices should be ON or OFF.

---

## 📊 Machine Learning Model

- Algorithm: Random Forest Classifier
- Task: Binary Classification (Occupied / Empty)
- Features Used:
  - Hour
  - Minute
  - Temperature
  - Light Level
  - Motion
- Output:
  - Occupancy (0 or 1)
  - Prediction Confidence

---

## 💻 Tech Stack

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

---

## 👨‍💻 Author

Prince  
Electronics Engineering Student with a strong interest in Machine Learning.

