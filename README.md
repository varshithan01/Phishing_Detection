# Phishing Detection

An educational Flask application that brings together three text and URL classifiers: phishing URL detection, SMS spam detection, and email spam detection.

![Phishing Detection overview](docs/images/phishing-detection-overview.svg)

> **Use responsibly:** This project is a demonstration, not a security product. A prediction can be wrong. Do not use it as the sole basis for security decisions, and do not submit private messages or sensitive information.

## What it does

| Detector | Input | How the prediction is produced |
| --- | --- | --- |
| URL | A URL | Extracts URL, domain/WHOIS, and fetched-page features, then uses a PyCaret model. |
| SMS | Message text | Transforms text with the saved vectorizer, then predicts with the saved classifier. |
| Email | Message text | A saved scikit-learn pipeline applies `CountVectorizer` and Multinomial Naive Bayes. |

The combined Flask interface is served by `integrated_app.py` and rendered from `new.html`. The individual URL, SMS, and email applications are also available in their respective directories.

## Detection workflow

![Detection workflow](docs/images/detection-workflow.svg)

### URL mechanism

1. The URL form submits its value to the combined Flask route.
2. `featureExtraction` derives URL characteristics such as length, path depth, dot count, shortening-service use, suspicious words, and a hyphen in the host.
3. The extractor looks up domain information with WHOIS and requests the page to inspect iframe, mouse-over, and redirect signals.
4. The three page signals are transformed with the saved PCA model. The extracted values are assembled into a feature row for the saved PyCaret classifier.
5. The UI displays the predicted label as a secure/phishing-style result.

### SMS mechanism

1. The submitted text is transformed by `sms/vectorizer.pkl`.
2. The transformed text is classified by `sms/spam_model.pkl`.
3. The interface displays **Spam** or **Ham**.

### Email mechanism

1. The submitted text is passed to the saved email classification pipeline.
2. Its `CountVectorizer` converts text into token counts; Multinomial Naive Bayes predicts the class.
3. The interface displays **Spam** or **Ham**.

## Run locally

The combined application expects to be started from the repository root because its model and feature-extractor paths are relative to that directory.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r Phishing-URL-Detection\requirements.txt
python integrated_app.py
```

Then open [http://127.0.0.1:5000](http://127.0.0.1:5000).

On macOS or Linux, create and activate the virtual environment with:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r Phishing-URL-Detection/requirements.txt
python integrated_app.py
```

The URL-only app can be started from its own directory after installing its requirements:

```bash
cd Phishing-URL-Detection
python app.py
```

The SMS and email directories also contain standalone Flask apps. Their model files and relative paths expect the working directory to be that service's directory.

## Repository layout

```text
.
├── integrated_app.py                 # Combined Flask routes and model loading
├── new.html                           # Combined interface
├── email/
│   ├── app.py                          # Standalone email detector
│   ├── spam_model.py                   # Email model training script
│   ├── spam.csv                        # Training dataset
│   └── spam_classifier.pkl             # Trained email pipeline
├── sms/
│   ├── app.py                          # Standalone SMS detector
│   ├── spam_model.pkl                  # Trained SMS classifier
│   ├── vectorizer.pkl                  # SMS text vectorizer
│   └── templates/index.html
├── Phishing-URL-Detection/
│   ├── app.py                          # Standalone URL detector
│   ├── featureExtractor.py             # URL/domain/page feature extraction
│   ├── extractorFunctions.py           # Feature helper functions
│   ├── model/                           # Saved URL classifier and PCA model
│   └── templates/index.html
└── docs/images/                        # README diagrams (SVG)
```

## Important limitations and safety

- **URL scanning makes outbound requests.** The URL extractor performs WHOIS lookups and fetches the submitted URL. Do not expose this development server to untrusted users: the current implementation does not enforce URL allowlists, block private/network-local destinations, or set a request timeout.
- **Predictions are not guarantees.** The models rely on their training data and hand-engineered features; new attack patterns, benign lookalikes, and network failures can affect results.
- **Model files are serialized Python objects.** They can be version-sensitive and should only be loaded from trusted sources.
- **Dependency pins differ.** The URL requirements pin scikit-learn 1.4.2, while `sms/requirements.txt` pins 1.3.0. These are separate service manifests; the combined app loads all models in one process, so verify model loading in your chosen environment.
- **Development server only.** The Flask apps use `app.run()` and are intended for local development, not production deployment.
- **Dataset privacy and licensing.** Review `email/spam.csv` and its provenance, licensing, and privacy implications before redistributing or using the dataset.

## Models and data

The repository includes pre-trained model artifacts so the apps do not need to train a model at startup. `email/spam_model.py` can retrain the email classifier from `email/spam.csv`; run it from the `email` directory to preserve its relative paths.

## Contributing

1. Create a virtual environment and install the dependencies for the service you are changing.
2. Run the relevant Flask app locally and exercise its prediction form.
3. Keep model artifacts and their compatible dependency versions documented.
4. Avoid committing secrets, private message data, logs, or Python cache files.

## Disclaimer

This repository is provided for learning and demonstration. It does not guarantee that a URL, SMS, or email is safe or malicious. Always verify suspicious content through trusted security tools and channels.
