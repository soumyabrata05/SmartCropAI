
import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="SmartCrop AI",
    page_icon="🌱",
    layout="wide"
)

# Load trained model
model = joblib.load("crop_model.pkl")

# Custom styling
st.markdown("""
<style>
.stApp {
    background: #f5f8f4;
}
.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}
.hero {
    background: linear-gradient(120deg, #123d2b, #28734b);
    padding: 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white;
    font-size: 38px;
    margin-bottom: 8px;
}
.hero p {
    color: #e0f0e5;
    font-size: 16px;
}
.section-title {
    color: #174b32;
    font-size: 23px;
    font-weight: 700;
}
.result {
    background: #e4f3e7;
    border: 1px solid #a9d5b3;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    margin-top: 20px;
}
.result h2 {
    color: #176438;
    font-size: 32px;
}
div.stButton > button {
    background: #237447;
    color: white;
    border-radius: 9px;
    border: none;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}
div.stButton > button:hover {
    background: #175c36;
    color: white;
}
footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="hero">
    <h1>🌱 SmartCrop AI</h1>
    <p>Intelligent Crop Recommendation System</p>
    <p>Helping farmers explore suitable crops using soil and climate data.</p>
</div>
""", unsafe_allow_html=True)

# Information cards
c1, c2, c3 = st.columns(3)
c1.metric("Input Parameters", "7")
c2.metric("Crop Categories", "22")
c3.metric("Model", "Random Forest")

st.markdown("---")
st.markdown('<p class="section-title">🌾 Enter Soil & Climate Details</p>',
            unsafe_allow_html=True)
st.write("Provide the following values to get a crop prediction.")

# Input form
with st.form("crop_form"):
    left, right = st.columns(2)

    with left:
        st.subheader("🧪 Soil Nutrients")
        N = st.number_input("Nitrogen (N)", 0.0, value=90.0)
        P = st.number_input("Phosphorus (P)", 0.0, value=42.0)
        K = st.number_input("Potassium (K)", 0.0, value=43.0)
        ph = st.number_input("Soil pH", 0.0, 14.0, value=6.5)

    with right:
        st.subheader("🌤️ Climate Conditions")
        temperature = st.number_input("Temperature (°C)", value=25.0)
        humidity = st.number_input(
            "Humidity (%)", 0.0, 100.0, value=80.0
        )
        rainfall = st.number_input("Rainfall (mm)", 0.0, value=200.0)

    submitted = st.form_submit_button("🌱 Recommend Crop")

if submitted:
    input_data = pd.DataFrame(
        [[N, P, K, temperature, humidity, ph, rainfall]],
        columns=[
            "N", "P", "K", "temperature",
            "humidity", "ph", "rainfall"
        ]
    )

    prediction = model.predict(input_data)[0]

    st.markdown(f"""
    <div class="result">
        <h2>🌾 {prediction.title()}</h2>
        <p style="color:#285b3c;">
            Recommended crop predicted by SmartCrop AI
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "This prediction is based on the model's training dataset. "
        "It is not a guarantee of real-world crop suitability."
    )

st.markdown("---")
st.markdown(
    "<center>🌱 SmartCrop AI | Machine Learning Project</center>",
    unsafe_allow_html=True
)
