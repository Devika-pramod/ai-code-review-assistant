from flask import Blueprint, redirect, url_for, flash
from flask_login import login_required, current_user

from models import db
from models.review import Review

delete_bp = Blueprint("delete", __name__)


@delete_bp.route("/review/<int:review_id>/delete", methods=["POST"])
@login_required
def delete_review(review_id):

    review = Review.query.get_or_404(review_id)

    if review.user_id != current_user.id:
        flash("Unauthorized access.", "danger")
        return redirect(url_for("dashboard.dashboard"))

    db.session.delete(review)
    db.session.commit()

    flash("Review deleted successfully!", "success")

    return redirect(url_for("dashboard.dashboard"))