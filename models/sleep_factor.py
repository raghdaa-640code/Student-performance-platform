from models import db


class SleepFactor(db.Model):

    __tablename__ = "sleep_factors"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    sleep_hours = db.Column(db.Float, nullable=False)

    staying_up_before_exams = db.Column(db.Boolean, nullable=False)

    exercise_hours = db.Column(db.Float)

    social_media_hours = db.Column(db.Float)

    student = db.relationship("Student", backref="sleep_factor")