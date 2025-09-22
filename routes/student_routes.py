'''from flask import Blueprint, render_template, request, redirect, url_for, session
from models.student import Student
from models.feedback import Feedback
from models.db import DatabaseConnection

student_bp = Blueprint("student", __name__)

@student_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        Student.register(request.form["name"], request.form["email"], request.form["password"])
        return redirect(url_for("student.login"))
    return render_template("register.html", title="Register")

@student_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        student = Student.authenticate(request.form["email"], request.form["password"])
        if student:
            session["student_id"] = student["student_id"]
            return redirect(url_for("student.submit_feedback"))
    return render_template("login.html", title="Student Login")

@student_bp.route("/submit_feedback", methods=["GET", "POST"])
def submit_feedback():
    if "student_id" not in session:
        return redirect(url_for("student.login"))

    db = DatabaseConnection()
    db.execute("SELECT * FROM courses")
    courses = db.fetchall()
    db.close()

    if request.method == "POST":
        Feedback.submit(session["student_id"], request.form["course_id"], request.form["rating"], request.form["comments"])
        return redirect(url_for("student.submit_feedback"))

    return render_template("feedback_form.html", title="Submit Feedback", courses=courses)'''
#--------------------------
'''from flask import Blueprint, render_template, request, redirect, url_for, session
from models.student import Student
from models.feedback import Feedback
from models.db import DatabaseConnection
from models.exceptions import DuplicateFeedbackError   # ✅ Add this import

student_bp = Blueprint("student", __name__)

@student_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        Student.register(request.form["name"], request.form["email"], request.form["password"])
        return redirect(url_for("student.login"))
    return render_template("register.html", title="Register")

@student_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        student = Student.authenticate(request.form["email"], request.form["password"])
        if student:
            session["student_id"] = student["student_id"]
            return redirect(url_for("student.submit_feedback"))
    return render_template("login.html", title="Student Login")

@student_bp.route("/submit_feedback", methods=["GET", "POST"])
def submit_feedback():
    if "student_id" not in session:
        return redirect(url_for("student.login"))

    student_id = session["student_id"]

    db = DatabaseConnection()
    # Fetch courses with a LEFT JOIN to check which ones this student already submitted
    db.execute("""
        SELECT c.course_id, c.course_name, c.faculty_name,
               CASE WHEN f.feedback_id IS NOT NULL THEN 1 ELSE 0 END AS already_submitted
        FROM courses c
        LEFT JOIN feedback f 
            ON c.course_id = f.course_id AND f.student_id = %s
    """, (student_id,))
    courses = db.fetchall()
    db.close()

    if request.method == "POST":
        Feedback.submit(student_id, request.form["course_id"], request.form["rating"], request.form["comments"])
        flash("Feedback submitted successfully!", "success")
        return redirect(url_for("student.submit_feedback"))

    return render_template("feedback_form.html", title="Submit Feedback", courses=courses)'''
#-------------------------------------------------------

import logging
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.student import Student
from models.feedback import Feedback
from models.db import DatabaseConnection
from models.exceptions import DuplicateFeedbackError

student_bp = Blueprint("student", __name__)

@student_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        Student.register(name, email, password)
        logging.info("New student registered: %s (%s)", name, email)

        flash("Registration successful! Please log in.", "success")
        return redirect(url_for("student.login"))

    return render_template("register.html", title="Register")


@student_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        student = Student.authenticate(email, password)
        if student:
            session["student_id"] = student["student_id"]
            logging.info("Student logged in: %s", email)
            return redirect(url_for("student.submit_feedback"))
        else:
            logging.warning("Failed login attempt for email: %s", email)
            flash("Invalid email or password. Please try again.", "error")

    return render_template("login.html", title="Student Login")


@student_bp.route("/submit_feedback", methods=["GET", "POST"])
def submit_feedback():
    if "student_id" not in session:
        flash("Please login to submit feedback.", "warning")
        return redirect(url_for("student.login"))

    student_id = session["student_id"]

    db = DatabaseConnection()
    db.execute("""
        SELECT c.course_id, c.course_name, c.faculty_name,
               CASE WHEN f.feedback_id IS NOT NULL THEN 1 ELSE 0 END AS already_submitted
        FROM courses c
        LEFT JOIN feedback f 
            ON c.course_id = f.course_id AND f.student_id = %s
    """, (student_id,))
    courses = db.fetchall()
    db.close()

    if request.method == "POST":
        course_id = request.form["course_id"]
        rating = request.form["rating"]
        comments = request.form["comments"]

        try:
            Feedback.submit(student_id, course_id, rating, comments)
            logging.info("Feedback submitted: student_id=%s, course_id=%s, rating=%s", student_id, course_id, rating)
            flash("Feedback submitted successfully!", "success")
        except DuplicateFeedbackError:
            logging.warning("Duplicate feedback attempt: student_id=%s, course_id=%s", student_id, course_id)
            flash("You have already submitted feedback for this course.", "error")

        return redirect(url_for("student.submit_feedback"))

    return render_template("feedback_form.html", title="Submit Feedback", courses=courses)


