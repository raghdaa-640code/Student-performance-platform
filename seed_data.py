from app import app
from models import db
from models.student import Student
from models.user import User
import random

with app.app_context():

    for i in range(1000):

        # =========================
        # 1. CREATE USER FIRST
        # =========================
        user = User(
             full_name=f"Student {i}",
             email=f"student{i}@test.com",
             password="123456",
             role="student"
         )

        db.session.add(user)
        db.session.flush()  # عشان ناخد user.id قبل commit

        # =========================
        # 2. CREATE STUDENT
        # =========================
        student = Student(

            user_id=user.id,

            # STEP 1
            educational_stage=random.choice(["University", "High School"]),
            department=random.choice(["CS", "IS", "AI", "Business"]),
            academic_year=random.choice(["1st", "2nd", "3rd", "4th"]),

            previous_gpa=random.uniform(0, 4),
            current_gpa=random.uniform(0, 4),

            # STEP 2
            study_hours=random.uniform(1, 10),
            study_style=random.choice(["Visual", "Auditory", "Reading"]),
            attendance=random.uniform(30, 100),
            assignment_completion=random.uniform(30, 100),

            # STEP 3
            father_education=random.choice(["High School", "Bachelor", "Master"]),
            mother_education=random.choice(["High School", "Bachelor", "Master"]),
            family_support=random.choice(["Low", "Medium", "High"]),
            internet_access=random.choice(["Yes", "No"]),

            # STEP 4
            teacher_interaction=random.choice(["Low", "Medium", "High"]),
            teaching_method=random.choice(["Traditional", "Interactive"]),
            class_size=random.randint(20, 80),
            discipline=random.choice(["Low", "Medium", "High"]),

            # STEP 5
            sleep_hours=random.uniform(4, 10),
            social_media_hours=random.uniform(0, 8),
            exercise_hours=random.uniform(0, 5),
        )

        db.session.add(student)

    db.session.commit()

    print("✅ 100 FULL STUDENTS CREATED SUCCESSFULLY")