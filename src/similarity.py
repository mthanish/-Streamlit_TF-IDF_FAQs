def calculate_cosine_similarity(vector_a, vector_b):
    from sklearn.metrics.pairwise import cosine_similarity
    import numpy as np

    # Ensure the input vectors are numpy arrays
    vector_a = np.array(vector_a).reshape(1, -1)
    vector_b = np.array(vector_b).reshape(1, -1)

    # Calculate cosine similarity
    similarity_score = cosine_similarity(vector_a, vector_b)[0][0]
    return similarity_score