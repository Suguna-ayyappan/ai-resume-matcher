from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer()

def get_embeddings(texts):
    return vectorizer.fit_transform(texts).toarray()

def transform_query(query):
    return vectorizer.transform([query]).toarray()[0]