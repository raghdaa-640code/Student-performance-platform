from flask_sqlalchemy import SQLAlchemy

from models import db

# =========================
# DIM STUDENT
# =========================
class DimStudent(db.Model):
    __tablename__ = "dim_student"

    student_id = db.Column(db.Integer, primary_key=True)
    education_stage = db.Column(db.String(50))
    department = db.Column(db.String(100))
    academic_year = db.Column(db.String(30))


# =========================
# FACT TABLE
# =========================
class FactStudentPerformance(db.Model):
    __tablename__ = "fact_student_performance"

    fact_id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(db.Integer)

    study_hours = db.Column(db.Float)
    attendance = db.Column(db.Float)
    assignment_completion = db.Column(db.Float)

    sleep_hours = db.Column(db.Float)
    social_media_hours = db.Column(db.Float)
    exercise_hours = db.Column(db.Float)

    family_support = db.Column(db.Integer)
    discipline = db.Column(db.Integer)

    performance_score = db.Column(db.Float)