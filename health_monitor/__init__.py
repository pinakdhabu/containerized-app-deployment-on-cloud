from flask import Flask
import os

def create_app():
    # Ensure logs directory exists
    os.makedirs("logs", exist_ok=True)

    app = Flask(__name__)
    # Register routes
    from .routes import register_routes
    register_routes(app)
    return app
