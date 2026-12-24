from flask import Flask, request, render_template
import sys
import joblib
from joblib import load
from pycaret.classification import load_model, predict_model

# Add paths for imports
sys.path.append('Phishing-URL-Detection')
from featureExtractor import featureExtraction

# Load models
model_url = load_model('Phishing-URL-Detection/model/phishingdetection')
model_sms = load('sms/spam_model.pkl')
vectorizer_sms = load('sms/vectorizer.pkl')
clf_email = joblib.load('email/spam_classifier.pkl')

def predict_url(url):
    data = featureExtraction(url)
    result = predict_model(model_url, data=data)
    prediction_score = result['prediction_score'][0]
    prediction_label = result['prediction_label'][0]

    return {
        'prediction_label': prediction_label,
        'prediction_score': prediction_score * 100,
    }

def predict_sms(sms_text):
    vectorized_text = vectorizer_sms.transform([sms_text])
    prediction = model_sms.predict(vectorized_text)[0]
    result = "Spam" if prediction == 1 else "Ham"
    return {'result': result, 'text': sms_text}

def predict_email(email):
    prediction = clf_email.predict([email])[0]
    result = "Spam" if prediction == 1 else "Ham"
    return {'result': result, 'text': email}

app = Flask(__name__, template_folder='.')

@app.route("/", methods=["GET", "POST"])
def index():
    data_url = None
    data_sms = None
    data_email = None
    url = None
    sms_text = None
    email_text = None
    if request.method == "POST":
        if 'url' in request.form:
            url = request.form["url"]
            data_url = predict_url(url)
        elif 'sms_text' in request.form:
            sms_text = request.form['sms_text']
            data_sms = predict_sms(sms_text)
        elif 'email' in request.form:
            email_text = request.form['email']
            data_email = predict_email(email_text)
    return render_template('new.html', data_url=data_url, url=url, data_sms=data_sms, sms_text=sms_text, data_email=data_email, email=email_text)

if __name__ == "__main__":
    app.run(debug=True)
