from datetime import datetime

from models import db


class Review(db.Model):
    __tablename__ = "reviews"

    id = db.Column(db.Integer, primary_key=True)

    filename = db.Column(db.String(255), nullable=False)

    language = db.Column(db.String(50))

    pylint_score = db.Column(db.String(50))

    bandit_result = db.Column(db.Text)

    radon_result = db.Column(db.Text)

    ai_feedback = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))