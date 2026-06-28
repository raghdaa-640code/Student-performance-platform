from werkzeug.security import generate_password_hash

from app import app
from models import db
from models.user import User


admins = [
    {
        "full_name": "System Administrator",
        "email": "admin1@eduinsight.com",
        "password": "Admin@123"
    },
    {
        "full_name": "Academic Manager",
        "email": "admin2@eduinsight.com",
        "password": "Admin@123"
    },
    {
        "full_name": "Data Analyst",
        "email": "admin3@eduinsight.com",
        "password": "Admin@123"
    },
    {
        "full_name": "Platform Manager",
        "email": "admin4@eduinsight.com",
        "password": "Admin@123"
    }
]


with app.app_context():

    for admin in admins:

        existing = User.query.filter_by(email=admin["email"]).first()

        if existing:
            print(f"{admin['email']} already exists.")
            continue

        new_admin = User(
            full_name=admin["full_name"],
            email=admin["email"],
            password=generate_password_hash(admin["password"]),
            role="admin"
        )

        db.session.add(new_admin)

    db.session.commit()

    print("Admins created successfully.")