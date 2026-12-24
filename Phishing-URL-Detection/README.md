# Phishing URL Detection System

A machine learning-based system for detecting phishing URLs using advanced feature extraction and classification techniques.

## 🎯 Project Overview

This project implements a robust phishing URL detection system that achieves **96.7% accuracy** in distinguishing between legitimate and malicious URLs. The system uses a combination of machine learning techniques including TF-IDF vectorization, Principal Component Analysis (PCA), and Random Forest classification.

## 🚀 Features

- **High Accuracy**: 96.7% accuracy on test dataset
- **Real-time Detection**: Web-based interface for instant URL checking
- **Comprehensive Feature Analysis**: Extracts 12+ URL features for detection
- **Easy Deployment**: Flask-based web application
- **Production Ready**: Clean, optimized code structure

## 🛠️ Technology Stack

- **Backend**: Python 3.11, Flask
- **Machine Learning**: PyCaret, Scikit-learn, Pandas
- **Feature Extraction**: TF-IDF, PCA, URL analysis
- **Web Framework**: Flask with Bootstrap frontend

## 📊 Model Performance

- **Accuracy**: 96.7%
- **Algorithm**: Random Forest Classifier
- **Features**: 12+ URL-based features
- **Dimensionality Reduction**: PCA (100 components)

## 🏃‍♂️ Quick Start

### Prerequisites

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
# Web interface
python app.py
# Visit http://localhost:5000

# Command line testing
python main.py
```

### Sample URLs for Testing

- **Phishing**: `https://bafybeifqd2yktzvwjw5g42l2ghvxsxn76khhsgqpkaqfdhnqf3kiuiegw4.ipfs.dweb.link/`
- **Legitimate**: `https://chat.openai.com`

## 📁 Project Structure

```
python-phishing-url-detection/
├── app.py                 # Flask web application
├── main.py               # Standalone prediction script
├── requirements.txt      # Python dependencies
├── extractorFunctions.py # Feature extraction utilities
├── featureExtractor.py   # URL feature extraction
├── model/
│   ├── pca_model.pkl     # PCA transformation model
│   └── phishingdetection.pkl # Main ML model
├── templates/
│   └── index.html        # Web interface
└── README.md            # Project documentation
```

## 🔧 Features Extracted

1. **URL Length**
2. **URL Depth** (number of '/')
3. **Tiny URL detection**
4. **Prefix/Suffix patterns**
5. **Number of dots**
6. **Sensitive words detection**
7. **Domain age**
8. **Domain expiration**
9. **Special symbols**
10. **iFrame detection**
11. **Mouse over events**
12. **Web forwarding**

## 🌐 Web Interface

The application provides a clean, responsive web interface where users can:

- Paste URLs for instant analysis
- View clear security status (Secure/Phishing)
- Get confidence scores for predictions

## 🚢 Deployment

### Local Development

```bash
python app.py
```

### Production Deployment

Use a production WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn app:app
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 📞 Contact

For questions or support, please open an issue on GitHub.
