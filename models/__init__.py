from flask_sqlalchemy import SQLAlchemy

# SQLAlchemy instance
db = SQLAlchemy()

# Import all models
from models.user import User
from models.student import Student
from models.study_factor import StudyFactor
from models.family_factor import FamilyFactor
from models.school_factor import SchoolFactor
from models.sleep_factor import SleepFactor
from models.performance import Performance
from models.recommendation import Recommendation
from models.performance_history import PerformanceHistory