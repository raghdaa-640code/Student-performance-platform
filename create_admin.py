from app import app
from models import db
from models.user import User

from werkzeug.security import generate_password_hash

admins = [
    {
        "name": "Admin One",
        "email": "admin1@edu.com",
        "password": "admin123"
    },
    {
        "name": "Admin Two",
        "email": "admin2@edu.com",
        "password": "admin123"
    },
    {
        "name": "Admin Three",
        "email": "admin3@edu.com",
        "password": "admin123"
    },
    {
        "name": "Admin Four",
        "email": "admin4@edu.com",
        "password": "admin123"
    }
]

with app.app_context():

    for a in admins:

        exist = User.query.filter_by(email=a["email"]).first()

        if not exist:

            user = User(
                full_name=a["name"],
                email=a["email"],
                password=generate_password_hash(a["password"]),
                role="admin"
            )

            db.session.add(user)

    db.session.commit()

print("4 Admins Created Successfully.")