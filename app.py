from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, session
from config import Config
from models import db
from datetime import timedelta

app = Flask(__name__)
app.config.from_object(Config)

# ================= SESSION =================
app.secret_key = Config.SECRET_KEY or "eduinsight-secret"
app.config["SESSION_PERMANENT"] = True
app.permanent_session_lifetime = timedelta(days=1)

@app.before_request
def make_session_permanent():
    session.permanent = True

# ================= DB INIT =================
db.init_app(app)

# ================= BLUEPRINTS =================
from routes.auth import auth_bp
from routes.student import student_bp
from routes.admin import admin_bp
from routes.chat import chat_bp

app.register_blueprint(auth_bp)
app.register_blueprint(student_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(chat_bp)

# ================= HOME =================
@app.route("/")
def home():
    return render_template("auth/login.html")

# ================= ERRORS =================
@app.errorhandler(404)
def page_not_found(e):
    return render_template("errors/404.html"), 404

@app.errorhandler(500)
def server_error(e):
    return render_template("errors/500.html"), 500

# ================= RUN =================
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)