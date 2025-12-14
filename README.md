# 🩺 Multi Disease Prediction System 🧬

A Machine Learning–based web application that predicts the likelihood of
Liver Disease, Kidney Disease, and Parkinson’s Disease based on user input.
The system uses trained ML models in the backend and Streamlit for the user interface.

---

## 👨‍💻 Developed By
Ashwin

---

## 🎯 Project Objectives

- Predict multiple diseases using Machine Learning
- Provide a simple and user-friendly interface
- Display prediction confidence using charts
- Keep all ML processing in the backend
- Build a modular and scalable system

---

## 🧠 Diseases Covered

Liver Disease  
Kidney Disease  
Parkinson’s Disease  

---

## 🏗 Project Structure

MDP/
├── app.py  
├── predict.py  
├── clean_liver.py  
├── clean_kidney.py  
├── clean_parkinson.py  
├── train_liver.py  
├── train_kidney.py  
├── train_parkinson.py  
├── data/  
│   ├── liver_cleaned.csv  
│   ├── kidney_cleaned.csv  
│   └── parkinson_cleaned.csv  
├── models/  
│   ├── liver_model.pkl  
│   ├── kidney_model.pkl  
│   ├── parkinson_model.pkl  
│   ├── liver_scaler.pkl  
│   ├── kidney_scaler.pkl  
│   └── parkinson_scaler.pkl  
└── README.md  

---

## ⚙️ Technologies Used

- Python  
- Pandas  
- NumPy  
- Scikit-learn  
- Streamlit  
- Altair  
- Joblib  

---

## 🔄 Project Workflow

1. Data collection from public medical datasets  
2. Data cleaning and preprocessing  
3. Feature scaling where required  
4. Model training using ML algorithms  
5. Model evaluation using accuracy and confusion matrix  
6. Prediction using trained models  
7. Visualization of prediction confidence  
8. Web application deployment using Streamlit  

---

## 📊 Visualization

- Prediction confidence displayed using bar charts
- Charts appear only after prediction
- Consistent visualization for all diseases

---

## 🔐 Data Privacy

- No user data is stored
- No database is used
- Inputs are processed only in memory
- Suitable for academic and demonstration purposes

---

## ▶️ How to Run the Project

1. Install required libraries

pip install streamlit pandas numpy scikit-learn altair joblib

2. Run the application

streamlit run app.py

---

## 🚀 Future Enhancements

- Add more diseases
- Generate downloadable reports
- Deploy on cloud platforms
- Add authentication and security layers

---

## ✅ Project Status

Completed and submission-ready.

---

## 📌 Conclusion

This project demonstrates a complete machine learning pipeline integrated
with a user-friendly web interface for multi-disease prediction.
