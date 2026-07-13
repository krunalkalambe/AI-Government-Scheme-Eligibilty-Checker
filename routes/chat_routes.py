from flask import Blueprint
from flask import request
from flask import jsonify

from services.ai_service import \
    get_scheme_recommendation

chat_bp = Blueprint(
    "chat",
    __name__
)

@chat_bp.route(
    "/chat",
    methods=["POST"]
)
def chat():

    data = request.json

    profile = data["profile"]

    result = get_scheme_recommendation(
        profile
    )

    return jsonify({
        "response": result
    })