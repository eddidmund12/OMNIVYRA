from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.services.paper_service import PaperService

papers_bp= Blueprint("papers", __name__, url_prefix="/api/v1/papers")

@papers_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload():
    user_id=get_jwt_identity()
    file=request.files.get("file")
    success, message, paper, status = PaperService.upload(file, user_id)
    if not success:
        return jsonify({
            "success": False,
            "message": message
        }), status
    return jsonify({
        "success": True,
        "message": message,
        "paper": paper.to_dict()
    }), status


@papers_bp.route("/<paper_id>", methods=["GET"])
@jwt_required()
def get_paper(paper_id):
    success, message, paper, status= PaperService.get_paper(paper_id)
    if not success:
        return jsonify({
            "success": success,
            "message": message
        }), status
    return jsonify({
        "success": success,
        "message": message,
        "paper": paper.to_dict()
    }), status