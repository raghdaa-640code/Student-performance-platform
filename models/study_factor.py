from models import db


class StudyFactor(db.Model):

    __tablename__ = "study_factors"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    study_hours = db.Column(db.Float, nullable=False)

    study_style = db.Column(db.String(50), nullable=False)

    attendance = db.Column(db.Float)

    assignment_completion = db.Column(db.Float)

    student = db.relationship("Student", backref="study_factor")