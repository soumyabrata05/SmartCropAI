# 🌱 SmartCrop AI

## AI-Based Smart Crop Recommendation System

### About
SmartCrop AI is a machine-learning application that recommends a crop based on soil nutrients and climatic conditions.

### Input Parameters
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- Soil pH
- Rainfall

### Technology Used
- Python
- Pandas
- Scikit-learn
- Random Forest Classifier
- Streamlit
- Joblib

### Model Performance
The Random Forest model achieved approximately 99.55% accuracy on the held-out test dataset.

### How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

### Limitations
The model is trained on a public dataset. Its predictions are not guaranteed to be suitable for every real-world farming condition and should not replace expert agricultural advice.

### Developed for
ML Sprint 2026 — SmartCrop AI Project.
