# Streamlit TF-IDF FAQs

This project is a lightweight Streamlit application that utilizes a TF-IDF pipeline to provide answers to frequently asked questions (FAQs) based on user queries. The application leverages cosine similarity to match user input with the most relevant FAQ entries.

## Project Structure

```
streamlit-tfidf-faqs
├── app.py                # Main entry point for the Streamlit application
├── src                   # Source code directory
│   ├── tfidf_pipeline.py # Contains the TF-IDF pipeline and similarity calculations
│   ├── faqs.py          # Loads FAQ data from a JSON file
│   ├── similarity.py     # Calculates cosine similarity between vectors
│   └── utils.py         # Utility functions for text preprocessing
├── data                  # Directory containing data files
│   └── faqs.json        # Sample FAQs in JSON format
├── requirements.txt      # Python package dependencies
├── .gitignore            # Files and directories to ignore by Git
└── README.md             # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd streamlit-tfidf-faqs
   ```

2. Create a virtual environment (optional but recommended):
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:
   ```
   streamlit run app.py
   ```

## Usage

Once the application is running, you can enter your queries in the provided input field. The application will return the most relevant FAQ based on the cosine similarity of your input with the stored FAQs.

## Functionality Overview

- **TF-IDF Vectorization**: The application uses TF-IDF to convert text data into numerical vectors.
- **Cosine Similarity**: It calculates the cosine similarity between the user query and the FAQ entries to find the best match.
- **Dynamic FAQ Loading**: FAQs are loaded from a JSON file, allowing for easy updates and modifications.

Feel free to contribute to the project or modify it for your own use!