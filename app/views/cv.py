from flask import Blueprint, render_template
from ..models.cv import get_cv_data

cv_bp = Blueprint("cv", __name__, url_prefix="")

@cv_bp.route("/cv")
def cv_page():
    ctx = get_cv_data()
    # render template located at templates/cv/cv.html
    return render_template("cv/cv.html", **ctx)
