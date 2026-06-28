from models import db


class Student(db.Model):

    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    # =========================
    # STEP 1
    # =========================
    educational_stage = db.Column(db.String(50), nullable=False)
    department = db.Column(db.String(100), nullable=False)
    academic_year = db.Column(db.String(30), nullable=False)

    previous_gpa = db.Column(db.Float, nullable=False, default=0)
    current_gpa = db.Column(db.Float, default=0)

    # =========================
    # STEP 2
    # =========================
    study_hours = db.Column(db.Float, default=0)
    study_style = db.Column(db.String(50))
    attendance = db.Column(db.Float, default=0)
    assignment_completion = db.Column(db.Float, default=0)

    # =========================
    # STEP 3
    # =========================
    father_education = db.Column(db.String(100))
    mother_education = db.Column(db.String(100))
    family_support = db.Column(db.String(30))
    internet_access = db.Column(db.String(10))

    # =========================
    # STEP 4
    # =========================
    teacher_interaction = db.Column(db.String(30))
    teaching_method = db.Column(db.String(100))
    class_size = db.Column(db.Integer)
    discipline = db.Column(db.String(30))

    # =========================
    # STEP 5
    # =========================
    sleep_hours = db.Column(db.Float, default=0)
    social_media_hours = db.Column(db.Float, default=0)
    exercise_hours = db.Column(db.Float, default=0)

    # =========================
    # DATE
    # =========================
    submission_date = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    user = db.relationship("User", backref="student")