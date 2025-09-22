from flask import Blueprint, render_template, request, redirect, url_for, session
from models.admin import Admin
from models.feedback import Feedback
from flask import send_file

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        admin = Admin.authenticate(request.form["username"], request.form["password"])
        if admin:
            session["admin_id"] = admin["admin_id"]
            return redirect(url_for("admin.view_feedback"))
        else:
            error = "Invalid username or password"
    return render_template("admin_login.html", title="Admin Login", error=error)

@admin_bp.route("/view_feedback")
def view_feedback():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    feedback_data = Feedback.get_all()
    return render_template("admin_feedback_list.html", title="Feedback List", feedback_data=feedback_data)
'''@admin_bp.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        admin = Admin.authenticate(request.form["username"], request.form["password"])
        if admin:
            session["admin_id"] = admin["admin_id"]
            logging.info("Admin logged in successfully (id=%s)", admin["admin_id"])
            return redirect(url_for("admin.view_feedback"))
        else:
            logging.warning("Failed admin login attempt with username: %s", request.form["username"])
            error = "Invalid username or password"
    return render_template("admin_login.html", title="Admin Login", error=error)'''

'''@admin_bp.route("/download_logs")
def download_logs():
    if "admin_id" not in session:
        return redirect(url_for("admin.login"))
    logging.info("Admin downloaded app.log")
    return send_file("logs/app.log", as_attachment=True)'''
