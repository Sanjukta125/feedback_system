import logging
import os
from flask import Flask, render_template
from routes.student_routes import student_bp
from routes.admin_routes import admin_bp

# Create logs folder if it doesn't exist
if not os.path.exists("logs"):
    os.makedirs("logs")

# Configure logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Initialize Flask app
app = Flask(__name__)
app.config.from_pyfile("config.py")

# Register Blueprints
app.register_blueprint(student_bp)
app.register_blueprint(admin_bp)

# Home Route
@app.route("/")
def home():
    logging.info("Home page accessed")
    return render_template("home.html", title="Home")

if __name__ == "__main__":
    print("\n=== Flask app starting ===")
    print("Open in browser: http://127.0.0.1:5000/\n")
    app.run(debug=True, host="127.0.0.1", port=5000)
