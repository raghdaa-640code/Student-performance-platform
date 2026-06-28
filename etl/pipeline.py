import pandas as pd
from models import db
from models.student import Student
from app import app


# =========================
# 1. EXTRACT
# =========================
def extract_students():

    with app.app_context():

        students = Student.query.all()

        data = []

        for s in students:
            data.append({
                "id": s.id,
                "user_id": s.user_id,
                "education_stage": s.educational_stage,
                "department": s.department,
                "academic_year": s.academic_year,
                "previous_gpa": s.previous_gpa,
                "current_gpa": s.current_gpa
            })

        return pd.DataFrame(data)


# =========================
# 2. TRANSFORM
# =========================
def transform_data(df):

    # تنظيف البيانات
    df = df.dropna()

    # تحويل GPA
    df["previous_gpa"] = df["previous_gpa"].astype(float)

    # Feature Engineering بسيط
    df["performance_level"] = df["previous_gpa"].apply(
        lambda x: "high" if x >= 3.5 else "medium" if x >= 2.5 else "low"
    )

    return df


# =========================
# 3. LOAD
# =========================
def load_data(df):

    output_path = "etl/output_students.csv"
    df.to_csv(output_path, index=False)

    print(f"ETL Completed ✔ Saved to {output_path}")


# =========================
# RUN PIPELINE
# =========================
def run_etl():

    print("Starting ETL Pipeline...")

    df = extract_students()
    print("Extract Done:", len(df))

    df = transform_data(df)
    print("Transform Done")

    load_data(df)

    print("ETL Finished Successfully 🚀")


# تشغيل مباشر
if __name__ == "__main__":
    run_etl()