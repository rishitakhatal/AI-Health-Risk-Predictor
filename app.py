import streamlit as st
import joblib
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Health Risk Predictor", layout="wide")

st.title("AI Health Risk Predictor")
st.write("AI system that analyzes lifestyle data to estimate disease risk.")

model = joblib.load("models/health_model.pkl")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Personal Data")
    age = st.slider("Age",18,70)
    bmi = st.slider("BMI",18.0,35.0)
    sleep = st.slider("Sleep Hours",3,9)
    exercise = st.slider("Exercise Level",1,5)

with col2:
    st.subheader("Lifestyle Data")
    sugar = st.slider("Sugar Intake",1,5)
    stress = st.slider("Stress Level",1,10)
    screen = st.slider("Screen Time",1,12)

if st.button("Analyze Health Risk"):

    data = np.array([[age,bmi,sleep,exercise,sugar,stress,screen]])

    prediction = model.predict(data)

    risk_score = int((bmi + stress + sugar*5)/3)

    st.subheader("AI Risk Assessment")

    if prediction[0] == 1:
        st.error("High Risk Detected")
    else:
        st.success("Low Risk")

    st.metric("Lifestyle Risk Score", risk_score)

    st.subheader("Risk Factor Analysis")

    labels = ["BMI","Stress","Sugar"]
    values = [bmi,stress,sugar]

    fig, ax = plt.subplots()
    ax.bar(labels, values)
    ax.set_ylabel("Risk Level")
    st.pyplot(fig)

    st.subheader("AI Recommendations")

    if bmi > 28:
        st.write("• Maintain healthy BMI through exercise.")

    if sleep < 6:
        st.write("• Improve sleep schedule.")

    if stress > 7:
        st.write("• Consider stress management techniques.")

    if sugar > 3:
        st.write("• Reduce sugar intake.")