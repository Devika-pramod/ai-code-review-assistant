from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from models import db
from models.review import Review

edit_bp = Blueprint("edit", __name__)


@edit_bp.route("/review/<int:review_id>/edit", methods=["GET", "POST"])
@login_required
def edit_review(review_id):

    review = Review.query.get_or_404(review_id)

    # Prevent users from editing someone else's review
    if review.user_id != current_user.id:
        flash("Unauthorized access.", "danger")
        return redirect(url_for("dashboard.dashboard"))

    if request.method == "POST":

        review.filename = request.form["filename"]
        review.ai_feedback = request.form["ai_feedback"]

        db.session.commit()

        flash("Review updated successfully!", "success")

        return redirect(
            url_for("review.view_review", review_id=review.id)
        )

    return render_template(
        "edit_review.html",
        review=review
    )