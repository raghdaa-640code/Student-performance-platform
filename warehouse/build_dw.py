import pandas as pd
from models import db
from models.student import Student
from app import app

from warehouse.models_dw import DimStudent, FactStudentPerformance


# =========================
# EXTRACT FROM MAIN DB
# =========================
def extract():

    with app.app_context():
        students = Student.query.all()

        data = []

        for s in students:
            data.append({
                "student_id": s.id,
                "education_stage": s.educational_stage,
                "department": s.department,
                "academic_year": s.academic_year,

                # placeholders (from wizard later)
                "study_hours": 5,
                "attendance": 80,
                "assignment_completion": 75,
                "sleep_hours": 7,
                "social_media_hours": 3,
                "exercise_hours": 2,
                "family_support": 2,
                "discipline": 2,
                "performance_score": 85
            })

        return pd.DataFrame(data)


# =========================
# LOAD DIMENSIONS
# =========================
def load_dimensions(df):

    for _, row in df.iterrows():

        dim = DimStudent(
            student_id=row["student_id"],
            education_stage=row["education_stage"],
            department=row["department"],
            academic_year=row["academic_year"]
        )

        db.session.add(dim)

    db.session.commit()


# =========================
# LOAD FACT TABLE
# =========================
def load_fact(df):

    for _, row in df.iterrows():

        fact = FactStudentPerformance(
            student_id=row["student_id"],
            study_hours=row["study_hours"],
            attendance=row["attendance"],
            assignment_completion=row["assignment_completion"],
            sleep_hours=row["sleep_hours"],
            social_media_hours=row["social_media_hours"],
            exercise_hours=row["exercise_hours"],
            family_support=row["family_support"],
            discipline=row["discipline"],
            performance_score=row["performance_score"]
        )

        db.session.add(fact)

    db.session.commit()


# =========================
# RUN DW PIPELINE
# =========================
def run_dw():

    with app.app_context():

        print("Starting Data Warehouse Build...")

        df = extract()

        load_dimensions(df)
        print("Dimensions Loaded ✔")

        load_fact(df)
        print("Fact Table Loaded ✔")

        print("Data Warehouse Ready 🚀")


if __name__ == "__main__":
    run_dw()