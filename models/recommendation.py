from models import db


class Recommendation(db.Model):

    __tablename__ = "recommendations"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    recommendation_text = db.Column(db.Text, nullable=False)

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    student = db.relationship("Student", backref="recommendations")