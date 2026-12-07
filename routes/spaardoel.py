from flask import Blueprint, render_template

spaardoel_bp = Blueprint("spaardoel", __name__)

@spaardoel_bp.route("/spaardoel")
def spaardoel():
    return render_template("spaardoel.html")