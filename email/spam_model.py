import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import joblib

# Load dataset
data = pd.read_csv('spam.csv')

# Drop any unnamed columns if present
data = data.loc[:, ~data.columns.str.contains('^Unnamed')]

# Add binary target column 'Spam'
data['Spam'] = data['Category'].apply(lambda x: 1 if x == 'spam' else 0)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(data['Message'], data['Spam'], test_size=0.25, random_state=42)

# Create a pipeline with CountVectorizer and MultinomialNB
clf = Pipeline([
    ('vectorizer', CountVectorizer()),
    ('nb', MultinomialNB())
])

# Train the model
clf.fit(X_train, y_train)

# Save the trained model to a .pkl file
joblib.dump(clf, 'spam_classifier.pkl')

# Example emails to predict
emails = [
    'Sounds great! Are you home now?',
    'Will u meet ur dream partner soon? Is ur career off 2 a flyng start? 2 find out free, txt HORO followed by ur star sign, e. g. HORO ARIES'
]

# Predict and print results
predictions = clf.predict(emails)
print("Predictions for example emails:", predictions)

# Print model accuracy on test set
accuracy = clf.score(X_test, y_test)
print(f"Model accuracy on test set: {accuracy:.4f}")
