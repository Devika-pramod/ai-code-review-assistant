from flask import (
    Blueprint,
    request,
    current_app,
    flash,
    redirect,
    url_for
)

from flask_login import login_required, current_user

from models import db
from models.review import Review

from services.file_service import (
    allowed_file,
    save_uploaded_file
)

from services.pylint_service import run_pylint
from services.bandit_service import run_bandit
from services.radon_service import run_radon
from services.ai_service import generate_ai_review

upload_bp = Blueprint("upload", __name__)


@upload_bp.route("/upload", methods=["POST"])
@login_required
def upload():

    if "code_file" not in request.files:
        flash("No file selected", "danger")
        return redirect(url_for("dashboard.dashboard"))

    file = request.files["code_file"]

    if file.filename == "":
        flash("Please choose a file.", "warning")
        return redirect(url_for("dashboard.dashboard"))

    if not allowed_file(
        file.filename,
        current_app.config["ALLOWED_EXTENSIONS"]
    ):
        flash("Unsupported file type.", "danger")
        return redirect(url_for("dashboard.dashboard"))

    filepath, filename = save_uploaded_file(
        file,
        current_app.config["UPLOAD_FOLDER"]
    )

    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
      source_code = f.read()

    pylint_result = run_pylint(filepath)

    bandit_result = run_bandit(filepath)

    radon_result = run_radon(filepath)

    try:
      ai_review = generate_ai_review(
        source_code,
        pylint_result["report"],
        bandit_result,
        radon_result
    )
    except Exception as e:
      ai_review = f"AI Review Failed: {e}"

    review = Review(
        filename=filename,
        language="Python",
        pylint_score=pylint_result["score"],
        bandit_result=bandit_result,
        radon_result=radon_result,
        ai_feedback=ai_review,
        user_id=current_user.id
    )

    try:
      db.session.add(review)
      db.session.commit()
    except Exception:
      db.session.rollback()
      raise

    flash("Code analyzed successfully!", "success")

    return redirect(
        url_for(
            "review.view_review",
            review_id=review.id
        )
    )