import streamlit as st
import pandas as pd
import joblib

# Load Saved Model
model = joblib.load("smart_home_model.pkl")

st.title("🏠 SmartAdapt AI - Smart Home Automation")

st.markdown("### Enter Current Room Conditions")

# User Inputs
hour = st.number_input("Hour (0-23)", min_value=0, max_value=23)
minute = st.number_input("Minute (0-59)", min_value=0, max_value=59)
temperature = st.number_input("Temperature (°C)", min_value=0)
light_level = st.selectbox("Light Level", [0, 1])  # 0 = Low, 1 = Bright
motion = st.selectbox("Motion Detected", [0, 1])   # 0 = No, 1 = Yes

if st.button("Predict & Control"):

    new_data = pd.DataFrame({
        "Hour": [hour],
        "Minute": [minute],
        "Temperature": [temperature],
        "Light_Level": [light_level],
        "Motion": [motion]
    })

    prediction = model.predict(new_data)[0]
    probability = model.predict_proba(new_data)[0][1]

    st.subheader("Prediction Result")

    st.write("Occupancy Prediction:", prediction)
    st.write("Confidence:", round(probability, 2))

    # 🔥 Automation Logic
    if prediction == 1:

        st.success("Room Occupied ✅")

        if temperature > 28:
            st.write("AC: ON ❄️")
        elif temperature > 24:
            st.write("Fan: ON 🌪️")
        else:
            st.write("AC & Fan: OFF")

        if light_level == 0:
            st.write("Light: ON 💡")
        else:
            st.write("Light: OFF")

    else:
        st.warning("Room Empty 🚫")
        st.write("All Devices: OFF")
