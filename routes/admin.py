from flask import Blueprint, render_template, session, request, jsonify
from models.student import Student
from services.analytics_service import get_admin_stats, get_kpis, study_hours_distribution
from services.chatbot_service import ai_chatbot_response

admin_bp = Blueprint('admin', __name__)

# ================= CHAT =================
@admin_bp.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")

    response = ai_chatbot_response(message)

    return jsonify({"response": response})


# ================= DASHBOARD =================
@admin_bp.route("/admin/dashboard")
def dashboard():

    if session.get("user_role") != "admin":
        return "Unauthorized", 403

    students = Student.query.all() or []

    return render_template(
        "admin/dashboard.html",
        students=students,
        stats=get_admin_stats(),
        kpis=get_kpis(),
        study_dist=study_hours_distribution()
    )