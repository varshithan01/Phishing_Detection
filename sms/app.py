from flask import Flask, request, render_template
from joblib import load

app = Flask(__name__)

# Load the trained model and vectorizer
model = load('spam_model.pkl')
vectorizer = load('vectorizer.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        sms_text = request.form['sms_text']
        # Vectorize the input text
        vectorized_text = vectorizer.transform([sms_text])
        # Make prediction
        prediction = model.predict(vectorized_text)[0]
        # Assuming binary classification: 1 for Spam, 0 for Ham
        result = "Spam" if prediction == 1 else "Ham"
        return render_template('index.html', prediction=result, sms_text=sms_text)

if __name__ == '__main__':
    app.run(debug=True)
