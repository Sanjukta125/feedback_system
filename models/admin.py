from .db import DatabaseConnection

class Admin:
    @staticmethod
    def authenticate(username, password):
        db = DatabaseConnection()
        db.execute("SELECT * FROM admins WHERE username=%s", (username,))
        admin = db.fetchone()
        db.close()
        # ✅ simple plain text check
        if admin and admin["password"] == password:
            return admin
        return None
