from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
import json
import random
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import logging

# Set the cache folder for sentence-transformers to a persistent disk on Render
# This path will be mounted from the persistent disk during deployment.
os.environ['SENTENCE_TRANSFORMERS_HOME'] = '/var/data/model-cache'

# -------------------------------
# Flask Setup
# -------------------------------

app = Flask(__name__, static_folder="build", static_url_path="")
CORS(app, resources={r"/*": {"origins": "*"}}) # Enable global CORS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

WELCOME_MESSAGE = (
    "Hi, I'm the Vibeathon bot! Ask me anything about the event!"
)

# -------------------------------
# Chatbot Class
# -------------------------------
class CDSCChatbot:
    def __init__(self, intents_file="intents.json"):
        logger.info("Loading Sentence Transformer model...")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.intents = self.load_intents(intents_file)
        self.intent_embeddings = self.prepare_intent_embeddings()
        logger.info(f"Chatbot initialized with {len(self.intents)} intents")

    def load_intents(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data.get("intents", []) if isinstance(data, dict) else data
        except Exception as e:
            logger.error(f"Error loading intents: {e}")
            return []

    def prepare_intent_embeddings(self):
        intent_embeddings = {}
        for intent in self.intents:
            tag = intent["tag"]
            patterns = intent["patterns"]
            if patterns:
                embeddings = self.model.encode(patterns)
                intent_embeddings[tag] = {
                    "embeddings": embeddings,
                    "patterns": patterns,
                    "responses": intent["responses"],
                }
        return intent_embeddings

    def find_best_intent(self, user_message, similarity_threshold=0.5):
        if not user_message.strip():
            return self.get_fallback_intent()
        user_embedding = self.model.encode([user_message])
        best_intent, best_similarity, best_response = None, 0.0, None
        for tag, intent_data in self.intent_embeddings.items():
            if tag == "fallback":
                continue
            similarities = cosine_similarity(user_embedding, intent_data["embeddings"])[0]
            max_similarity = np.max(similarities)
            if max_similarity > best_similarity:
                best_similarity = max_similarity
                best_intent = tag
                best_response = intent_data["responses"]
        if best_similarity >= similarity_threshold and best_intent:
            return {
                "tag": best_intent,
                "confidence": float(best_similarity),
                "response": random.choice(best_response),
            }
        else:
            return self.get_fallback_intent()

    def get_fallback_intent(self):
        fallback = next((i for i in self.intents if i["tag"] == "fallback"), None)
        if fallback and fallback.get("responses"):
            return {
                "tag": "fallback",
                "confidence": 0.0,
                "response": random.choice(fallback["responses"]),
            }
        return {
            "tag": "fallback",
            "confidence": 0.0,
            "response": "I'm sorry, I don't understand that.",
        }

# -------------------------------
# Initialize Chatbot
# -------------------------------
try:
    chatbot = CDSCChatbot()
except Exception as e:
    logger.error(f"Failed to initialize chatbot: {e}")
    class ErrorChatbot:
        def find_best_intent(self, user_message):
            return {"response": f"CRITICAL ERROR: {e}", "confidence": 0.0, "tag": "error"}
    chatbot = ErrorChatbot()

# -------------------------------
# Routes
# -------------------------------
@app.route("/")
def index():
    if os.path.exists(os.path.join(app.static_folder, "index.html")):
        return send_from_directory(app.static_folder, "index.html")
    return "<h1>Backend Running</h1>", 200

@app.route("/chat", methods=["POST", "OPTIONS"])
def chat():
    if request.method == "OPTIONS":
        return jsonify({}), 200
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"error": "No message provided"}), 400
    user_message = data["message"]
    result = chatbot.find_best_intent(user_message)
    return jsonify(result)

@app.route("/welcome", methods=["GET"])
def welcome():
    return jsonify({"response": WELCOME_MESSAGE})

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "model_loaded": hasattr(chatbot, "model") and chatbot.model is not None,
        "intents_count": len(chatbot.intents) if hasattr(chatbot, "model") else 0
    })

# -------------------------------
# Run Flask
# -------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
