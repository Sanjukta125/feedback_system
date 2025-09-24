import os

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", "Admin@123"),
    "database": os.getenv("DB_NAME", "feedback_system"),
    "port": int(os.getenv("DB_PORT", 3306)),
    "ssl_ca": os.getenv("DB_SSL_CA")  # Optional: only if Aiven requires CA cert
}

SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
