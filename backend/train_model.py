import pandas as pd
import re
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("fake_news.csv")
df = df[['text', 'label']]

# Text cleaning
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'\W', ' ', text)
    return text

df['text'] = df['text'].apply(clean_text)

X = df['text']
y = df['label']

# Vectorization
vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
X = vectorizer.fit_transform(X)

# Train-test split (IMPORTANT: stratify)
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 🔥 MAIN FIX: class_weight='balanced'
model = LogisticRegression(
    max_iter=1000,
    class_weight='balanced'
)

model.fit(X_train, y_train)

# 🔍 VERY IMPORTANT: check label mapping
print("Model classes:", model.classes_)

# Save model
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("Model trained and saved successfully!")
