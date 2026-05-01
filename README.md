# 💻 Laptop Price Predictor

An end-to-end Machine Learning project that predicts laptop prices based on hardware specifications. The model is trained using XGBoost and deployed as an interactive Streamlit web application.

---

## 🚀 Live Demo

👉 https://laptop-price-predictor-aayush.streamlit.app

---

## 📌 Problem Statement

Laptop prices vary depending on specifications like RAM, storage, CPU, GPU, and display quality.
The goal of this project is to build a Machine Learning model that can accurately estimate laptop prices based on these features.

---

## ⚙️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* XGBoost
* Streamlit

---

## 📊 Features Used

* RAM (GB)
* SSD / HDD Storage
* CPU Type
* GPU Brand
* Display (PPI)
* Weight
* Touchscreen & IPS

---

## 🧠 Model Performance

* R² Score: ~0.96
* Cross-validation R²: ~0.92

---

## 🛠️ Application Features

* Interactive and user-friendly UI
* Real-time price prediction
* Displays price in ₹ (INR) and € (Euro)
* Clean and responsive layout

---

## 📊 Dataset

Dataset: **Laptop Specs and Price Dataset**
Source: Kaggle

The dataset includes laptop specifications such as RAM, storage, CPU, GPU, display resolution, and corresponding prices, which were used to train the prediction model.

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## 📁 Project Structure

```
laptop-price-predictor/
│
├── app.py
├── laptop_price_model.pkl
├── model_columns.pkl
├── requirements.txt
└── README.md
```

---

## 👨‍💻 Author

**Aayush Ingle**
GitHub: https://github.com/aayush-ingle

---

## 🌟 Key Highlights

* End-to-end ML pipeline (Data → Model → Deployment)
* Feature engineering and model optimization
* Real-world deployment using Streamlit Cloud
* Portfolio-ready project
