import streamlit as st
import json
import os
from src.tfidf_pipeline import TFIDFPipeline  # use the TFIDFPipeline implementation in src/

def load_faqs(path: str):
    # try several candidate locations (project root, same folder, data/)
    base = os.path.dirname(__file__)
    candidates = [path, os.path.join(base, path), os.path.join(base, "data", path)]
    for p in candidates:
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                raw = f.read()
            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                raise ValueError(f"File {p} does not contain valid JSON")
            # normalize to list of dicts
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                if "faqs" in data and isinstance(data["faqs"], list):
                    return data["faqs"]
                return [data]
            raise ValueError("FAQ JSON must be a list or object")
    raise FileNotFoundError(f"FAQ file not found. Tried: {candidates}")

def main():
    st.title("IntelliBot - FAQ Chatbot")
    try:
        faqs = load_faqs("faqs.json")
    except Exception as e:
        st.error(str(e))
        return

    # validate each item is a dict with required keys
    for i, item in enumerate(faqs):
        if not isinstance(item, dict) or "question" not in item or "answer" not in item:
            st.error(f"Invalid FAQ at index {i}: expected dict with 'question' and 'answer' keys")
            return

    questions = [faq["question"] for faq in faqs]
    # Build TF-IDF pipeline and fit on FAQ questions
    pipeline = TFIDFPipeline()
    pipeline.fit_transform(questions)

    # User input
    user_query = st.text_input("Ask a question:")
    
    if user_query:
        # Get similarity scores from the TF-IDF pipeline
        similarities = pipeline.get_similarity(user_query)
        best_match_index = int(similarities.argmax())

        # Display the best matching FAQ
        st.subheader("Best Match:")
        st.write(f"**Question:** {faqs[best_match_index]['question']}")
        st.write(f"**Answer:** {faqs[best_match_index]['answer']}")

if __name__ == "__main__":
    main()