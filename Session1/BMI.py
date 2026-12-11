import streamlit as st
st.write("Hello")
st.title("BMI CALCULATOR")
name = st.text_input("Enter a name")
height_cm = st.number_input("Height (cm)", min_value=100, max_value=250, value=170)
weight_kg = st.number_input("Weight (kg)", min_value=20, max_value=200, value=65)
if st.button("Calculate my BMI"):
    bmi = weight_kg / (height_cm / 100) ** 2
    st.write(f"{name}, your BMI is {bmi:.1f}")