
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

# PAGE CONFIG
st.set_page_config(
    page_title="StudySense AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# LOAD MODEL
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "notebooks" / "study_performance_model.pkl"
model = joblib.load(MODEL_PATH)

# CUSTOM DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: radial-gradient(ellipse at top left, #302044 0%, #171322 45%, #100e19 100%);
    color: #F8F0FF;
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1200px;
    padding: 2rem 2rem 3rem;
}

[data-testid="stSidebar"] {
    background: #1D1729;
    border-right: 1px solid #44304F;
}

[data-testid="stSidebar"] * {
    color: #F3E8FF;
}

.hero {
    background: linear-gradient(120deg, #633B72, #9B5C91, #C27DAF);
    padding: 36px;
    border-radius: 24px;
    margin-bottom: 30px;
    box-shadow: 0 12px 40px rgba(192, 117, 178, .15);
}

.hero h1 {
    color: white;
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #FBE8F7;
    font-size: 15px;
}

.section-title {
    color: #F4C9E8;
    font-size: 23px;
    font-weight: 700;
    margin: 20px 0 15px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(45, 34, 58, .82);
    border: 1px solid #57415F;
    border-radius: 20px;
}

label, .stMarkdown, p {
    color: #F3E8FF;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background: #292036;
    border: 1px solid #71577C;
    border-radius: 10px;
}

input, textarea {
    color: white !important;
}

.stSelectbox label,
.stNumberInput label {
    color: #E9C7E4 !important;
    font-weight: 600;
}

.stCheckbox label {
    color: #F3E8FF !important;
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #D879B8, #A78BFA);
    color: #211329;
    border: none;
    border-radius: 13px;
    height: 52px;
    font-size: 16px;
    font-weight: 800;
    width: 100%;
    transition: .2s;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] button:hover {
    background: linear-gradient(90deg, #E99BCB, #C4B5FD);
    color: #211329;
    border: none;
}

.result-card {
    background: linear-gradient(135deg, #392541, #292039);
    border: 1px solid #A66D9F;
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    margin-top: 20px;
}

.result-card h2 {
    color: #F5B8DF;
    font-size: 30px;
}

.result-card p {
    color: #E9D5F2;
}

.metric-card {
    background: #2B2238;
    border: 1px solid #644B70;
    border-radius: 17px;
    padding: 20px;
    text-align: center;
}

.metric-card h3 {
    color: #E8B8DD;
    font-size: 14px;
}

.metric-card h2 {
    color: #FFFFFF;
    font-size: 30px;
}

hr {
    border-color: #493750;
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}


/* DARK INPUT FIELDS */

/* Text input and number input */
.stApp input {
    background-color: #30243D !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #A78BFA !important;
}

/* Select box */
.stApp div[data-baseweb="select"] > div {
    background-color: #30243D !important;
    border: 1px solid #A78BFA !important;
}

.stApp div[data-baseweb="select"] * {
    color: #FFFFFF !important;
}

/* Dropdown menu */
div[data-baseweb="popover"] {
    background-color: #30243D !important;
}

div[data-baseweb="menu"] {
    background-color: #30243D !important;
}

div[data-baseweb="menu"] * {
    color: #FFFFFF !important;
}

/* Input placeholder */
.stApp input::placeholder {
    color: #C4B5FD !important;
}

/* Focus effect */
.stApp input:focus {
    border: 1px solid #F0ABFC !important;
    box-shadow: 0 0 8px rgba(240, 171, 252, 0.35) !important;
}


/* DARK STUDY RECOMMENDATION BOXES */

div[data-testid="stAlert"] {
    background: linear-gradient(135deg, #35243F, #292039) !important;
    border: 1px solid #A78BFA !important;
    border-radius: 14px !important;
    color: #F5DDF5 !important;
}

div[data-testid="stAlert"] p {
    color: #F5DDF5 !important;
}

div[data-testid="stAlert"] svg {
    fill: #E9A6D4 !important;
}

/* Success and info messages */
div[data-testid="stAlert"] * {
    color: #F5DDF5 !important;
}


</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("# 🎓 StudySense AI")
    st.markdown("*Your academic performance companion*")
    st.divider()

    st.markdown("### ✨ About this project")
    st.write(
        "An AI-powered application that predicts student "
        "performance using machine learning."
    )

    st.divider()
    st.markdown("### 🧠 Model Information")
    st.write("**Algorithm:** Logistic Regression")
    st.write("**Features:** 5")
    st.write("**Dataset:** UCI Student Performance")

    st.divider()
    st.caption("Made with Python & Streamlit 💗")

# HERO
st.markdown("""
<div class="hero">
    <h1>✨ Study Performance Predictor</h1>
    <p>Understand academic performance. Identify potential risks.
    Make smarter study decisions.</p>
    <span>💗 AI-powered academic insights</span>
</div>
""", unsafe_allow_html=True)

# INTRODUCTION
st.markdown(
    '<div class="section-title">🌸 Student Information</div>',
    unsafe_allow_html=True
)
st.write("Enter the student's details to generate an AI prediction.")

times = {
    "< 2 hours": 1,
    "2–5 hours": 2,
    "5–10 hours": 3,
    "> 10 hours": 4
}

# INPUT FORM
with st.form("student_form"):

    with st.container(border=True):
        st.markdown("### 📚 Study Habits")

        col1, col2, col3 = st.columns(3)

        with col1:
            studytime = st.selectbox(
                "Weekly study time",
                list(times.keys())
            )

        with col2:
            absences = st.number_input(
                "Absences",
                min_value=0,
                max_value=93,
                value=0
            )

        with col3:
            failures = st.number_input(
                "Past failures",
                min_value=0,
                max_value=3,
                value=0
            )

    with st.container(border=True):
        st.markdown("### 💜 Student Support")

        col1, col2 = st.columns(2)

        with col1:
            schoolsup = st.checkbox("🏫 Extra educational support")

        with col2:
            internet = st.checkbox(
                "🌐 Internet access at home",
                value=True
            )

    submitted = st.form_submit_button(
        "✨ Predict Student Performance"
    )

# PREDICTION
if submitted:

    student_data = pd.DataFrame([{
        "studytime": times[studytime],
        "absences": absences,
        "failures": failures,
        "schoolsup": int(schoolsup),
        "internet": int(internet)
    }])

    prediction = model.predict(student_data)[0]
    probabilities = model.predict_proba(student_data)[0]

    pass_probability = probabilities[
        list(model.classes_).index(1)
    ]
    fail_probability = probabilities[
        list(model.classes_).index(0)
    ]

    st.markdown("---")
    st.markdown(
        '<div class="section-title">🎯 Prediction Results</div>',
        unsafe_allow_html=True
    )

    if prediction == 1:
        result_text = "PASS"
        result_message = "The model predicts a passing result."
    else:
        result_text = "AT RISK"
        result_message = "The model predicts a failing result."

    st.markdown(f"""
    <div class="result-card">
        <h2>💗 {result_text}</h2>
        <p>{result_message}</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <h3>🌸 Pass Probability</h3>
            <h2>{pass_probability * 100:.1f}%</h2>
        </div>
        """, unsafe_allow_html=True)
        st.progress(float(pass_probability))

    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <h3>💜 Fail Probability</h3>
            <h2>{fail_probability * 100:.1f}%</h2>
        </div>
        """, unsafe_allow_html=True)
        st.progress(float(fail_probability))

    
    # RECOMMENDATIONS
    st.markdown(
        '<div class="section-title">🌷 Study Recommendations</div>',
        unsafe_allow_html=True
    )

    recommendations = []

    if failures > 0:
        recommendations.append(
            "💡 Give extra attention to subjects you struggled with previously."
        )

    if absences > 5:
        recommendations.append(
            "📚 Try to improve class attendance."
        )

    if times[studytime] <= 2:
        recommendations.append(
            "⏰ Consider increasing your weekly study time."
        )

    if not schoolsup:
        recommendations.append(
            "🤝 Consider seeking additional academic support if needed."
        )

    if failures == 0 and absences <= 5 and times[studytime] > 2:
        recommendations.append(
            "🌟 Keep maintaining your positive study habits!"
        )

    for recommendation in recommendations:
        st.markdown(
            f"""
            <div style="
                background: #111111;
                border: 1px solid #444444;
                border-left: 5px solid #777777;
                border-radius: 12px;
                padding: 18px;
                margin-bottom: 12px;
                color: #FFFFFF;
                font-size: 15px;
            ">
                {recommendation}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        "Probability values are model estimates, not guaranteed outcomes."
    )


    st.caption(
        "Probability values are model estimates, not guaranteed outcomes."
    )

# FOOTER
st.markdown("---")
st.markdown(
    "<center>Made with 💗 | StudySense AI</center>",
    unsafe_allow_html=True
)

st.caption(
    "Dataset: UCI Student Performance – Portuguese secondary-school students. "
    "This model is not validated for Sri Lankan university students."
)
