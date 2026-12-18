
import streamlit as st
import joblib
import pandas as pd

st.set_page_config(
    page_title="SmartCrop AI",
    page_icon="🌱",
    layout="wide"
)

model = joblib.load("crop_model.pkl")

st.markdown("""
<style>
.stApp {
    background: #f1f5ef;
}

.block-container {
    max-width: 1450px;
    padding: 1.5rem 3rem 3rem 3rem;
}

/* Hero */
.hero {
    background: linear-gradient(115deg, #102f23, #245b3c);
    padding: 55px 50px;
    border-radius: 20px;
    margin-bottom: 35px;
    min-height: 230px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.hero h1 {
    color: #ffffff !important;
    font-size: 48px !important;
    font-weight: 750;
    margin: 0;
}

.hero p {
    color: #d9eadb !important;
    font-size: 17px;
    margin-top: 12px;
}

/* Section titles */
.section-heading {
    font-size: 27px;
    font-weight: 700;
    color: #173e2b;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #667c6d;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Input panels */
[data-testid="stForm"] {
    background: #ffffff;
    padding: 30px;
    border: 1px solid #dce7dc;
    border-radius: 18px;
    box-shadow: 0 5px 20px rgba(30,60,35,0.04);
}

h3 {
    color: #245b3c !important;
}

/* Input fields */
[data-testid="stNumberInput"] label {
    color: #405d48 !important;
    font-weight: 600;
}

[data-testid="stNumberInput"] input {
    background: #ffffff !important;
    color: #654321 !important;
    -webkit-text-fill-color: #654321 !important;
    font-weight: 600 !important;
}

[data-testid="stNumberInput"] button {
    color: #654321 !important;
}

/* Submit button */
div[data-testid="stFormSubmitButton"] button {
    background: #245b3c !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    height: 52px;
    font-size: 17px;
    font-weight: 650;
    width: 100%;
}

div[data-testid="stFormSubmitButton"] button:hover {
    background: #173e2b !important;
}

/* Result */
.result {
    background: linear-gradient(120deg, #e1f0e3, #f5faf4);
    border: 1px solid #b9d8bd;
    border-radius: 18px;
    padding: 35px;
    margin-top: 28px;
    text-align: center;
}

.result-label {
    color: #52755b;
    font-size: 14px;
    text-transform: uppercase;
    letter-spacing: 2px;
}

.result h2 {
    color: #174c2e !important;
    font-size: 42px !important;
    margin: 10px 0;
}

.result p {
    color: #54705a !important;
}

.footer {
    text-align: center;
    color: #829487;
    font-size: 13px;
    padding: 30px 0 5px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# Hero banner
st.markdown("""
<div class="hero">
    <h1>🌱 SmartCrop AI</h1>
    <p>Smarter crop decisions begin with better soil insights.</p>
    <p>
        An AI-powered crop recommendation system using
        soil nutrients and climatic conditions.
    </p>
</div>
""", unsafe_allow_html=True)


# Main content
st.markdown(
    '<div class="section-heading">Crop Recommendation</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">Enter the available soil and environmental measurements to generate a crop prediction.</div>',
    unsafe_allow_html=True
)


with st.form("crop_form"):

    left, right = st.columns(2, gap="large")

    with left:
        st.markdown("### 🧪 Soil Nutrients")

        N = st.number_input(
            "Nitrogen (N)",
            min_value=0.0,
            value=90.0,
            help="Nitrogen content in the soil."
        )

        P = st.number_input(
            "Phosphorus (P)",
            min_value=0.0,
            value=42.0
        )

        K = st.number_input(
            "Potassium (K)",
            min_value=0.0,
            value=43.0
        )

        ph = st.number_input(
            "Soil pH",
            min_value=0.0,
            max_value=14.0,
            value=6.5
        )

    with right:
        st.markdown("### 🌤️ Climate Conditions")

        temperature = st.number_input(
            "Temperature (°C)",
            value=25.0
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=80.0
        )

        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            value=200.0
        )

    submitted = st.form_submit_button(
        "🌾 Generate Crop Recommendation"
    )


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
        <div class="result-label">Your predicted crop</div>
        <h2>🌾 {prediction.title()}</h2>
        <p>Prediction generated using the Random Forest model.</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "This is a dataset-based prediction, not a guarantee "
        "of real-world agricultural suitability."
    )


st.markdown("""
<div class="footer">
    SMARTCROP AI · Machine Learning Based Crop Recommendation
</div>
""", unsafe_allow_html=True)

