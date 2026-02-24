import streamlit as st
import pickle
import numpy as np

model = pickle.load(open("models/model.pkl", "rb"))
scaler = pickle.load(open("models/scaler.pkl", "rb"))
features = pickle.load(open("models/features.pkl", "rb"))

st.set_page_config(page_title="Threat Detection System", layout="wide")

st.title("🔐 Real-Time Threat Detection System")
st.write("Enter network traffic feature values below:")

user_inputs = []

for feature in features:
    value = st.number_input(f"{feature}", value=0.0)
    user_inputs.append(value)


if st.button("Detect Threat"):
    input_array = np.array([user_inputs])
    input_scaled = scaler.transform(input_array)

    prediction = model.predict(input_scaled)
    probability = model.predict_proba(input_scaled)[0][1]

    if prediction[0] == 0:
        st.success(" Normal Traffic Detected")
    else:
        st.error(" Attack Detected!")

    st.metric("Attack Probability", f"{probability*100:.2f}%")