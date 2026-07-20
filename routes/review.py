from flask import Blueprint, render_template

from flask_login import login_required

from models.review import Review

review_bp = Blueprint("review", __name__)


@review_bp.route("/review/<int:review_id>")
@login_required
def view_review(review_id):

    from flask import abort
    from flask_login import current_user

    review = Review.query.get_or_404(review_id)

    if review.user_id != current_user.id:
        abort(403)

    return render_template(
        "review.html",
        review=review
    )