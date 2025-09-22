from werkzeug.security import generate_password_hash, check_password_hash
from .db import DatabaseConnection

class Student:
    @staticmethod
    def register(name, email, password):
        db = DatabaseConnection()
        hashed_pw = generate_password_hash(password)
        db.execute("INSERT INTO students (name, email, password) VALUES (%s, %s, %s)",
                   (name, email, hashed_pw))
        db.close()

    @staticmethod
    def authenticate(email, password):
        db = DatabaseConnection()
        db.execute("SELECT * FROM students WHERE email=%s", (email,))
        student = db.fetchone()
        db.close()
        if student and check_password_hash(student["password"], password):
            return student
        return None
