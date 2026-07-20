import os

from flask import Flask

from config import Config
from models import db, login_manager

# Import models
from models.user import User
from models.review import Review
from routes.edit import edit_bp
# Import blueprints
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.upload import upload_bp
from routes.review import review_bp
from routes.delete import delete_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Create upload folder if it doesn't exist
    upload_folder = app.config["UPLOAD_FOLDER"]

    if not os.path.exists(upload_folder):
       os.makedirs(upload_folder)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(review_bp)
    app.register_blueprint(edit_bp)
    app.register_blueprint(delete_bp)
    # Create database tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
