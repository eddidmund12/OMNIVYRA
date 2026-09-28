from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required

from app.services.ai_service import AIService

ai_bp= Blueprint("ai", __name__, url_prefix="/api/v1/ai")

@ai_bp.route("/summary/<paper_id>", methods=["POST"])
@jwt_required()
def generate_summary(paper_id):
    success, message, summary, status = AIService.generate_summary(paper_id)
    if not success:
        return jsonify({
            "success": success,
            "message": message
        }), status
    return jsonify({
        "success": success,
        "message": message,
        "summary": summary
    }), status

@ai_bp.route("/question/<paper_id>", methods=["POST"])
@jwt_required()
def ask_question(paper_id):
    data= request.get_json()
    question= data.get("question")

    if not question:
        return jsonify({
            "success": False,
            "message": "Question is required."
        }), 400
    success, message, answer, status= AIService.ask_question(paper_id, question)

    if not success:
        return jsonify({
            "success": False,
            "message": message
        }), status

    return jsonify({
        "success": True,
        "message": message,
        "answer": answer
    }), status

@ai_bp.route("/flashcards/<paper_id>", methods=["POST"])
@jwt_required()
def generate_flashcards(paper_id):
    success, message, flashcards, status= AIService.generate_flashcards(paper_id)
    if not success:
        return jsonify({
            "success": False,
            "message": message
        }), status


@ai_bp.route("/quiz/<paper_id>", methods=["POST"])
@jwt_required()
def generate_quiz(paper_id):
    success, message, quizzes, status= AIService.generate_quiz(paper_id)

    if not success:
        return jsonify({
            "success": False,
            "message": message
        }), status
    return jsonify({
        "success": True,
        "message": message,
        "quizzes": quizzes
    }), status

@ai_bp.route("/explain/<paper_id>", methods=["POST"])
@jwt_required()
def explain_paper(paper_id):

    success, message, explanation, status = (
        AIService.generate_simple_explanation(paper_id)
    )

    if not success:
        return jsonify({
            "success": False,
            "message": message
        }), status

    return jsonify({
        "success": True,
        "message": message,
        "explanation": explanation
    }), status