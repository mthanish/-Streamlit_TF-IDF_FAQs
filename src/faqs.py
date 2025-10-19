def load_faqs():
    import json
    from pathlib import Path

    faqs_file = Path(__file__).parent.parent / 'data' / 'faqs.json'
    with open(faqs_file, 'r') as file:
        faqs = json.load(file)
    
    return faqs