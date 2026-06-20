import joblib

# Load model and vectorizer
model = joblib.load("model/phishing_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

# Get email input
email = input("Enter email text:\n")

# Convert text to numerical features
email_vector = vectorizer.transform([email])

# Predict
prediction = model.predict(email_vector)

# Confidence score
probability = model.predict_proba(email_vector)
confidence = max(probability[0]) * 100

# Display result
if prediction[0] == 1:
    print(f"\n🚨 Prediction: PHISHING")
    print(f"Confidence: {confidence:.2f}%")
else:
    print(f"\n✅ Prediction: SAFE")
    print(f"Confidence: {confidence:.2f}%")