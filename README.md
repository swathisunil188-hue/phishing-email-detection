# Phishing Email Detection System

A machine learning-based web application that detects whether an email is **phishing** or **safe** using Natural Language Processing (NLP) techniques.

## Features

- Detects phishing emails from text input
- Uses TF-IDF vectorization for text processing
- Trained using the Multinomial Naive Bayes algorithm
- Interactive web interface built with Streamlit
- Displays prediction confidence score
- Simple and user-friendly interface

## Tech Stack

- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib

## Project Structure

```text
PHISHING_EMAIL_DETECTION/
├── dataset/
├── model/
├── screenshot/
│   ├── phishing.png
│   └── safe.png
├── app.py
├── main.py
├── train_model.py
├── utils.py
├── test_utils.py
├── requirements.txt
└── README.md
```

## Dataset

The dataset contains email text and corresponding labels:

- `0` → Safe Email
- `1` → Phishing Email

> Note: Large dataset files are not included in this repository due to GitHub file size limitations.

## Machine Learning Pipeline

1. Load and preprocess email data
2. Convert text into numerical features using TF-IDF Vectorizer
3. Split data into training and testing sets
4. Train the model using Multinomial Naive Bayes
5. Evaluate model performance
6. Save the trained model and vectorizer using Joblib

## Model Performance

- Accuracy: **98%**

### Confusion Matrix

```text
[[11748   131]
 [  455 12412]]
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/phishing-email-detection.git
```

Move into the project directory:

```bash
cd phishing-email-detection
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Train the Model

If model files are not available, generate them by running:

```bash
python train_model.py
```

This command creates:

- `model/phishing_model.pkl`
- `model/vectorizer.pkl`

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the URL displayed in the terminal, usually:

```text
http://localhost:8501
```

## Screenshots

### Phishing Email Detection

![Phishing Result](screenshot/phishing.png)

### Safe Email Detection

![Safe Result](screenshot/safe.png)

## Future Improvements

- URL analysis and domain reputation checking
- Email header analysis
- Deep learning models
- Real-time email integration
- API deployment

## Author

Swathi Sunil

GitHub: https://github.com/swathisunil188-hue