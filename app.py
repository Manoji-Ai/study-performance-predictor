import joblib
import pandas as pd
import streamlit as st

model = joblib.load("model.joblib")

st.title("Study Performance Predictor")

times = {"< 2 hours": 1, "2-5 hours": 2, "5-10 hours": 3, "> 10 hours": 4}
studytime = st.selectbox("Weekly study time", list(times))
absences = st.number_input("Absences", 0, 93, 0)
failures = st.number_input("Past failures", 0, 3, 0)
schoolsup = st.checkbox("Extra educational support")
internet = st.checkbox("Internet access at home", value=True)


if st.button("Predict"):
    row = pd.DataFrame([{
        "studytime": times[studytime], "absences": absences, "failures": failures,
        "schoolsup": int(schoolsup), "internet": int(internet),
    }])
    if model.predict(row)[0] == 1:
        st.success("Prediction: Pass")
    else:
        st.error("Prediction: Fail (at risk)")
    st.caption("This is only a guide, based on Portuguese secondary school data.")
