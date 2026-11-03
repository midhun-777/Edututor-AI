
def load_knowledge_base():
    with open('knowledge_base/sample_content.txt', 'r') as f:
        return f.read()

def preprocess_text(text):
    return text.lower().strip()
