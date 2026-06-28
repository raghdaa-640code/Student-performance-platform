from flask import Blueprint, request, jsonify, session
from services.chatbot import ai_chatbot_response # لو الملف اسمه مختلف قولي لي

chat_bp = Blueprint("chat", __name__)


@chat_bp.route("/chat", methods=["POST"])
def chat():
    if not session.get("user_id"):
        return jsonify({"response": "Please login first"}), 401

    data = request.get_json()
    message = data.get("message", "")

    response = ai_chatbot_response(
        message=message,
        user_id=session.get("user_id")
    )

    return jsonify({"response": response})