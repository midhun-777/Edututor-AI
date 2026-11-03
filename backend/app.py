
from flask import Flask, request, jsonify
from flask_cors import CORS
import openai
import os
from utils import load_knowledge_base

app = Flask(__name__)
CORS(app)

openai.api_key = os.getenv("OPENAI_API_KEY", "your-api-key")

knowledge_base = load_knowledge_base()

@app.route('/ask', methods=['POST'])
def ask_question():
    try:
        data = request.json
        user_question = data.get('question', '')
        context = ""
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful tutor. Answer questions clearly and concisely."},
                {"role": "system", "content": f"Relevant context: {context}"},
                {"role": "user", "content": user_question}
            ],
            temperature=0.7
        )
        return jsonify({
            "answer": response.choices[0].message.content,
            "context_used": bool(context)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
