from flask import Blueprint, render_template, session, redirect, url_for, request
from models import db
from models.student import Student
import joblib
import os
from ml.preprocess import preprocess_input

student_bp = Blueprint("student", __name__)

# =========================
# LOAD MODEL
# =========================

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "models_output",
    "model.pkl"
)

model = None

try:
    model = joblib.load(MODEL_PATH)
except Exception:
    model = None


# =========================
# AI PREDICTION
# =========================

def predict_gpa_ml(student):

    if model is None:
        return None

    features = preprocess_input({

        "study_hours": student.study_hours,
        "attendance": student.attendance,
        "assignment_completion": student.assignment_completion,
        "sleep_hours": student.sleep_hours,
        "social_media_hours": student.social_media_hours,
        "exercise_hours": student.exercise_hours,
        "family_support": student.family_support,
        "discipline": student.discipline,
        "study_style": student.study_style

    })

    return float(model.predict([features])[0])


# =========================
# DROPOUT RISK
# =========================

def dropout_risk(student):

    score = (
        (100 - (student.previous_gpa or 0)) * 0.4 +
        (100 - (student.attendance or 0)) * 0.4 +
        (10 - (student.study_hours or 0)) * 2
    )

    if score > 80:
        return "High Risk 🔴"

    elif score > 50:
        return "Medium Risk 🟡"

    return "Low Risk 🟢"
# =========================
# STEP 1
# =========================
@student_bp.route("/wizard/step1", methods=["GET", "POST"])
def wizard_step1():

    if request.method == "POST":

        session["step1"] = request.form.to_dict()

        return redirect(url_for("student.wizard_step2"))

    return render_template("student/wizard_step1.html")


# =========================
# STEP 2
# =========================
@student_bp.route("/wizard/step2", methods=["GET", "POST"])
def wizard_step2():

    if request.method == "POST":

        session["step2"] = request.form.to_dict()

        return redirect(url_for("student.wizard_step3"))

    return render_template("student/wizard_step2.html")


# =========================
# STEP 3
# =========================
@student_bp.route("/wizard/step3", methods=["GET", "POST"])
def wizard_step3():

    if request.method == "POST":

        session["step3"] = request.form.to_dict()

        return redirect(url_for("student.wizard_step4"))

    return render_template("student/wizard_step3.html")


# =========================
# STEP 4
# =========================
@student_bp.route("/wizard/step4", methods=["GET", "POST"])
def wizard_step4():

    if request.method == "POST":

        session["step4"] = request.form.to_dict()

        return redirect(url_for("student.wizard_step5"))

    return render_template("student/wizard_step4.html")


# =========================
# STEP 5
# =========================
@student_bp.route("/wizard/step5", methods=["GET", "POST"])
def wizard_step5():

    if request.method == "POST":

        session["step5"] = request.form.to_dict()

        return redirect(url_for("student.wizard_review"))

    return render_template("student/wizard_step5.html")
# =========================
# REVIEW
# =========================
@student_bp.route("/wizard/review", methods=["GET", "POST"])
def wizard_review():

    data = {
        "step1": session.get("step1", {}),
        "step2": session.get("step2", {}),
        "step3": session.get("step3", {}),
        "step4": session.get("step4", {}),
        "step5": session.get("step5", {}),
    }

    if request.method == "POST":

        # التأكد من تسجيل الدخول
        if not session.get("user_id"):
            return redirect(url_for("auth.login"))

        # هل يوجد Student لهذا المستخدم؟
        student = Student.query.filter_by(
            user_id=session["user_id"]
        ).first()

        if student is None:

            student = Student(
                user_id=session["user_id"]
            )

            db.session.add(student)

        # =========================
        # STEP 1
        # =========================
        student.educational_stage = data["step1"].get("education_stage")
        student.department = data["step1"].get("department")
        student.academic_year = data["step1"].get("academic_year")

        student.previous_gpa = float(
            data["step1"].get("previous_gpa") or 0
        )

        student.current_gpa = float(
            data["step1"].get("current_gpa") or 0
        )

        # =========================
        # STEP 2
        # =========================
        student.study_hours = float(
            data["step2"].get("study_hours") or 0
        )

        student.study_style = data["step2"].get("study_style")

        student.attendance = float(
            data["step2"].get("attendance") or 0
        )

        student.assignment_completion = float(
            data["step2"].get("assignment_completion") or 0
        )

        # =========================
        # STEP 3
        # =========================
        student.father_education = data["step3"].get("father_education")
        student.mother_education = data["step3"].get("mother_education")
        student.family_support = data["step3"].get("family_support")
        student.internet_access = data["step3"].get("internet_access")

        # =========================
        # STEP 4
        # =========================
        student.teacher_interaction = data["step4"].get("teacher_interaction")
        student.teaching_method = data["step4"].get("teaching_method")

        student.class_size = int(
            data["step4"].get("class_size") or 0
        )

        student.discipline = data["step4"].get("discipline")

        # =========================
        # STEP 5
        # =========================
        student.sleep_hours = float(
            data["step5"].get("sleep_hours") or 0
        )

        student.social_media_hours = float(
            data["step5"].get("social_media_hours") or 0
        )

        student.exercise_hours = float(
            data["step5"].get("exercise_hours") or 0
        )

        # =========================
        # SAVE
        # =========================
        db.session.commit()

        # تنظيف بيانات الـ Wizard من الـ Session
        session.pop("step1", None)
        session.pop("step2", None)
        session.pop("step3", None)
        session.pop("step4", None)
        session.pop("step5", None)

        return redirect(url_for("student.dashboard"))

    return render_template(
        "student/wizard_review.html",
        data=data
    )
# =========================
# DASHBOARD
# =========================
@student_bp.route("/student/dashboard")
def dashboard():

    # التأكد من تسجيل الدخول
    if not session.get("user_id"):
        return redirect(url_for("auth.login"))

    # جلب بيانات الطالب
    student = Student.query.filter_by(
        user_id=session["user_id"]
    ).first()

    if student is None:
        return "Student profile not created yet", 200

    predicted_gpa = predict_gpa_ml(student)
    risk_level = dropout_risk(student)

    score = student.previous_gpa or 0

    if score >= 80:
        level = "Excellent 🟢"
        advice = "Keep going!"

    elif score >= 60:
        level = "Good 🟡"
        advice = "You can improve!"

    else:
        level = "Weak 🔴"
        advice = "Need more study!"

    # =========================
    # Data for Chart.js
    # =========================
    student_data = {
        "previous_gpa": student.previous_gpa or 0,
        "study_hours": student.study_hours or 0,
        "attendance": student.attendance or 0,
        "assignment_completion": student.assignment_completion or 0,
        "sleep_hours": student.sleep_hours or 0,
        "social_media_hours": student.social_media_hours or 0,
        "exercise_hours": student.exercise_hours or 0,
    }

    return render_template(
        "student/dashboard.html",
        student=student,
        student_data=student_data,
        level=level,
        advice=advice,
        predicted_gpa=predicted_gpa,
        risk_level=risk_level
    )