from .db import DatabaseConnection

class Feedback:
    @staticmethod
    def submit(student_id, course_id, rating, comments):
        db = DatabaseConnection()
        db.execute(
            "INSERT INTO feedback (student_id, course_id, rating, comments) VALUES (%s, %s, %s, %s)",
            (student_id, course_id, rating, comments)
        )
        db.close()

    @staticmethod
    def get_all():
        db = DatabaseConnection()
        db.execute("""
            SELECT f.feedback_id, s.name, c.course_name, f.rating, f.comments, f.created_at
            FROM feedback f
            JOIN students s ON f.student_id = s.student_id
            JOIN courses c ON f.course_id = c.course_id
        """)
        data = db.fetchall()
        db.close()
        return data
#------------------------------------------
'''from .db import DatabaseConnection
from .exceptions import DuplicateFeedbackError

class Feedback:
    @staticmethod
    def submit(student_id, course_id, rating, comments):
        db = DatabaseConnection()

        # Check for duplicate
        db.execute(
            "SELECT * FROM feedback WHERE student_id=%s AND course_id=%s",
            (student_id, course_id)
        )
        existing = db.fetchone()

        if existing:
            db.close()
            raise DuplicateFeedbackError("Duplicate feedback not allowed")

        # Otherwise insert
        db.execute(
            "INSERT INTO feedback (student_id, course_id, rating, comments) VALUES (%s, %s, %s, %s)",
            (student_id, course_id, rating, comments)
        )
        db.close()'''
