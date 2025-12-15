import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
import pickle

try:
    nltk.download('punkt', quiet=True)
    nltk.download('punkt_tab', quiet=True)
    nltk.download('stopwords', quiet=True)
except:
    pass
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text
def preprocess_text(text):
    text = clean_text(text)
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    tokens = [w for w in tokens if w not in stop_words]
    
    return ' '.join(tokens)
def make_dataset():
    texts = []
    labels = []
    positive_words = ['good', 'great', 'excellent', 'love', 'amazing', 'best']
    for i in range(5000):
        words = np.random.choice(positive_words, 10)
        text = ' '.join(words)
        texts.append(text)
        labels.append(1)
    negative_words = ['bad', 'terrible', 'hate', 'worst', 'awful', 'horrible']
    for i in range(5000):
        words = np.random.choice(negative_words, 10)
        text = ' '.join(words)
        texts.append(text)
        labels.append(0)
    
    return texts, labels
class Pipeline:
    def __init__(self, vectorizer_type='count', ngram=(1,1)):
        self.vectorizer_type = vectorizer_type
        self.ngram = ngram
        if vectorizer_type == 'count':
            self.vectorizer = CountVectorizer(ngram_range=ngram)
        else:
            self.vectorizer = TfidfVectorizer(ngram_range=ngram)
        
        self.model = LogisticRegression(max_iter=1000)
    
    def train(self, texts, labels):
        processed = []
        for text in texts:
            processed.append(preprocess_text(text))
        X = self.vectorizer.fit_transform(processed)
        self.model.fit(X, labels)
    def predict(self, texts):
        processed = []
        for text in texts:
            processed.append(preprocess_text(text))
        X = self.vectorizer.transform(processed)
        return self.model.predict(X)
    def save_pipeline(self, filename):
        with open(filename, 'wb') as f:
            pickle.dump(self, f)
# testing function
def test_vectorizers():
    print("making dataset...")
    texts, labels = make_dataset()
    X_train, X_test, y_train, y_test = train_test_split(texts, labels, test_size=0.2)
    print(f"train size: {len(X_train)}")
    print(f"test size: {len(X_test)}")
    print()
    configs = [
        ('CountVectorizer 1-gram', 'count', (1,1)),
        ('CountVectorizer 1-3 gram', 'count', (1,3)),
        ('TfidfVectorizer 1-gram', 'tfidf', (1,1)),
        ('TfidfVectorizer 1-3 gram', 'tfidf', (1,3))
    ]
    results = {}
    for name, vtype, ngram in configs:
        print(f"testing {name}...")
        # make pipeline
        pipe = Pipeline(vectorizer_type=vtype, ngram=ngram)
        pipe.train(X_train, y_train)
        predictions = pipe.predict(X_test)
        acc = accuracy_score(y_test, predictions)
        print(f"accuracy: {acc:.4f}")
        print()
        results[name] = {'accuracy': acc, 'pipeline': pipe}
    # find best
    best = max(results.items(), key=lambda x: x[1]['accuracy'])
    print(f"best model: {best[0]} with accuracy {best[1]['accuracy']:.4f}")
    best[1]['pipeline'].save_pipeline('best_pipeline.pkl')
    print("saved pipeline to best_pipeline.pkl")
    
    return best[1]['pipeline']
# run 
if __name__ == "__main__":
    best_pipe = test_vectorizers()
    print()
    print("testing on new examples:")
    test_examples = [
        "this is great and excellent",
        "really bad and terrible",
        "amazing product love it"
    ]
    predictions = best_pipe.predict(test_examples)
    for text, pred in zip(test_examples, predictions):
        sentiment = "positive" if pred == 1 else "negative"
        print(f"{text} -> {sentiment}")