from models import db


class PerformanceHistory(db.Model):

    __tablename__ = "performance_history"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    semester = db.Column(db.String(50), nullable=False)

    gpa = db.Column(db.Float, nullable=False)

    performance_score = db.Column(db.Float)

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    student = db.relationship("Student", backref="performance_history")