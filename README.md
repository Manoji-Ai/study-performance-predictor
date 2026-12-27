# 🎓 StudySense AI – Student Performance Predictor

An AI-powered web application that predicts student academic performance using Machine Learning and provides personalized study recommendations.

## 🌐 Live Demo

Try the application here:

[StudySense AI – Live App](https://study-performance-predictor-qffm5gseu2jwsmzbdbswcu.streamlit.app/)

## 🌟 Project Overview

StudySense AI uses student-related information to estimate academic performance. It helps identify students who may be at risk of failing and provides suggestions to improve their study habits.

## 🚀 Features

- Student performance prediction (Pass / At Risk)
- Pass and fail probability estimates
- Personalized study recommendations
- Interactive web interface built with Streamlit
- Machine Learning model using Logistic Regression

## 🛠️ Technologies Used

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## 📊 Dataset

This project uses the Student Performance Dataset from the UCI Machine Learning Repository.

The dataset contains information about Portuguese secondary-school students.

## 🧠 Machine Learning

- Algorithm: Logistic Regression
- Class imbalance handling: Balanced class weights
- Input features:
  - Study time
  - Absences
  - Previous failures
  - Extra educational support
  - Internet access

## 📁 Project Structure

```text
study-performance-predictor/
│
├── artifacts/
├── notebooks/
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## ▶️ How to Run

1. Clone the repository:

```bash
git clone https://github.com/Manoji-Ai/study-performance-predictor.git
```

2. Navigate to the project folder:

```bash
cd study-performance-predictor
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## ⚠️ Disclaimer

This project is an educational machine learning application. Predictions are estimates, not guaranteed academic outcomes. The model is trained on Portuguese secondary-school student data and has not been validated for other student populations.

## 👩‍💻 Author

**Manoji-Ai**

GitHub: https://github.com/Manoji-Ai