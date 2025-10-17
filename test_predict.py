from joblib import load
from sklearn.feature_extraction.text import TfidfVectorizer
import warnings

warnings.filterwarnings("ignore")

# Example demo
model = load("models_svc/Clean_svc.pkl")
vec = load("models_svc/Clean_tfidf.pkl")

text = ["The room was clean and comfortable."]
X = vec.transform(text)
pred = model.predict(X)
print("Predicted sentiment:", pred[0])
