class TFIDFPipeline:
    def __init__(self):
        from sklearn.feature_extraction.text import TfidfVectorizer
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = None

    def fit_transform(self, documents):
        self.tfidf_matrix = self.vectorizer.fit_transform(documents)

    def get_similarity(self, query):
        from sklearn.metrics.pairwise import cosine_similarity
        query_vector = self.vectorizer.transform([query])
        similarity_scores = cosine_similarity(query_vector, self.tfidf_matrix)
        return similarity_scores.flatten()