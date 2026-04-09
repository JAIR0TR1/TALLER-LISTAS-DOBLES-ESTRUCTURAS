"""
app.py
Flask Application Factory — Entry point for the web server.
"""

from flask import Flask, render_template
from backend.routes import api


def create_app() -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__, template_folder="templates")
    app.register_blueprint(api)

    @app.route("/")
    def index():
        """Serve the main frontend page."""
        return render_template("index.html")

    return app
