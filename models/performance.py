from models import db


class Performance(db.Model):

    __tablename__ = "performance"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    performance_score = db.Column(db.Float)

    performance_level = db.Column(db.String(30))

    prediction = db.Column(db.Float)

    student = db.relationship("Student", backref="performance")