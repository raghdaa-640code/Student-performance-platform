from models import db


class SchoolFactor(db.Model):

    __tablename__ = "school_factors"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    teacher_interaction = db.Column(db.String(50), nullable=False)

    teaching_method = db.Column(db.String(100), nullable=False)

    school_discipline = db.Column(db.String(50), nullable=False)

    class_size = db.Column(db.Integer, nullable=False)

    student = db.relationship("Student", backref="school_factor")