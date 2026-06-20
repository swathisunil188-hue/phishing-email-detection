import streamlit as st
import joblib

model = joblib.load("model/phishing_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

st.title("Phishing Email Detector")

email = st.text_area("Paste email text here:")

if st.button("Check Email"):
    if email.strip():
        email_vector = vectorizer.transform([email])
        prediction = model.predict(email_vector)[0]
        probability = model.predict_proba(email_vector)

        confidence = max(probability[0]) * 100

        if prediction == 1:
            st.error(f"⚠️ PHISHING ({confidence:.2f}% confidence)")
        else:
            st.success(f"✅ SAFE ({confidence:.2f}% confidence)")