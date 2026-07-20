from flask import Blueprint, render_template

from flask_login import login_required, current_user

from models.review import Review

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard")
@login_required
def dashboard():

    reviews = (
        Review.query
        .filter_by(user_id=current_user.id)
        .order_by(Review.created_at.desc())
        .all()
    )

    return render_template(
        "dashboard.html",
        reviews=reviews
    )
@dashboard_bp.route("/")
@login_required
def home():
    return dashboard()