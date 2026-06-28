from models import db


class FamilyFactor(db.Model):

    __tablename__ = "family_factors"

    id = db.Column(db.Integer, primary_key=True)

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("students.id"),
        nullable=False
    )

    father_education = db.Column(db.String(100), nullable=False)

    mother_education = db.Column(db.String(100), nullable=False)

    family_support = db.Column(db.String(50), nullable=False)

    internet_access = db.Column(db.Boolean, nullable=False)

    student = db.relationship("Student", backref="family_factor")