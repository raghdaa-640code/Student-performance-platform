import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:

    SECRET_KEY = os.environ.get("SECRET_KEY", "EduInsight_2026")

    # =========================
    # DATABASE (PRODUCTION READY)
    # =========================
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        "sqlite:///" + os.path.join(BASE_DIR, "database", "student_platform.db")
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False