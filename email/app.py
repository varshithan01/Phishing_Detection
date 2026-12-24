from flask import Flask, request, render_template_string
import joblib

app = Flask(__name__)

# Load the trained model
clf = joblib.load('spam_classifier.pkl')

@app.route('/')
def home():
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Email Spam Detection</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            form { margin-bottom: 20px; }
            input[type="text"] { width: 100%; padding: 10px; }
            button { padding: 10px 20px; background-color: #4CAF50; color: white; border: none; cursor: pointer; }
            button:hover { background-color: #45a049; }
        </style>
    </head>
    <body>
        <h1>Email Spam Detection</h1>
        <form action="/predict" method="post">
            <label for="email">Enter Email Message:</label><br>
            <input type="text" id="email" name="email" required><br><br>
            <button type="submit">Check Spam</button>
        </form>
    </body>
    </html>
    ''')

@app.route('/predict', methods=['POST'])
def predict():
    email = request.form['email']
    prediction = clf.predict([email])[0]
    result = "Spam" if prediction == 1 else "Ham"
    return render_template_string('''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Prediction Result</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            a { color: #4CAF50; text-decoration: none; }
        </style>
    </head>
    <body>
        <h1>Prediction Result</h1>
        <p>The email is classified as: <strong>{{ result }}</strong></p>
        <a href="/">Check another email</a>
    </body>
    </html>
    ''', result=result)

if __name__ == '__main__':
    app.run(debug=True)
