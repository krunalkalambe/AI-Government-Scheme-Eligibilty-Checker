from flask import Flask, render_template, redirect
from config import Config
from extensions import db

def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    from routes.chat_routes import chat_bp
    app.register_blueprint(chat_bp)

    with app.app_context():
        from models.user import User
        from models.scheme import Scheme

    # Start with Register page
    @app.route("/")
    def home():
        return redirect("/register")

    @app.route("/register")
    def register():
        return render_template("register.html")

    @app.route("/login")
    def login():
        return render_template("login.html")

    @app.route("/dashboard")
    def dashboard():
        return render_template("index.html")

    @app.route("/history")
    def history():
        return render_template("history.html")

    @app.route("/profile")
    def profile():
        return render_template("profile.html")

    return app


app = create_app()

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)